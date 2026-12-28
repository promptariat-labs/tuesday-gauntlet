"""Rate-limit check for a local login endpoint.

Usage:
    python test_rate_limit.py               # sequential, checks exact order
    python test_rate_limit.py --concurrent  # all at once, checks counts only
"""

import asyncio
import logging
import sys
import time

import httpx

URL = "http://127.0.0.1:8000/api/login"
TOTAL_REQUESTS = 10
ALLOWED_ATTEMPTS = 5
PAYLOAD = {"username": "ratelimit_test_user", "password": "wrong-password"}

EXPECTED = [401] * ALLOWED_ATTEMPTS + [429] * (TOTAL_REQUESTS - ALLOWED_ATTEMPTS)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
log = logging.getLogger("rate-limit-test")


async def attempt(client: httpx.AsyncClient, n: int) -> int:
    response = await client.post(URL, json=PAYLOAD)
    retry_after = response.headers.get("Retry-After")
    suffix = f" (Retry-After: {retry_after})" if retry_after else ""
    log.info("Request %2d -> %d%s", n, response.status_code, suffix)
    return response.status_code


async def main() -> int:
    concurrent = "--concurrent" in sys.argv[1:]
    start = time.perf_counter()

    try:
        # trust_env=False ignores any HTTP_PROXY settings
        async with httpx.AsyncClient(timeout=5.0, trust_env=False) as client:
            numbers = range(1, TOTAL_REQUESTS + 1)
            if concurrent:
                statuses = list(
                    await asyncio.gather(*(attempt(client, n) for n in numbers))
                )
            else:
                statuses = [await attempt(client, n) for n in numbers]
    except httpx.RequestError as exc:
        log.error("Request failed: %r", exc)
        print("FAIL")
        return 1

    log.info("Sent %d requests in %.2fs", TOTAL_REQUESTS, time.perf_counter() - start)

    # Concurrent requests can reach the server in any order, so compare counts
    actual = sorted(statuses) if concurrent else statuses
    if actual == EXPECTED:
        print("PASS")
        return 0

    log.error("Expected: %s", EXPECTED)
    log.error("Actual:   %s", actual)
    print("FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
