# Claude Desktop and Umber-Finch

Promptariat · The Fine Print · December 28, 2026

## What the numbers mean

The [LiteLoaderCC Windows report](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md) describes a live exchange and a separate offline replay. The 153 native calls and 136 fields describe the offline Windows test. The report used a local test process and some placeholder inputs. It cannot tell us what every account transmitted, how the service used the output, or how long the service retained data.

## Follow the episode

| Time | Evidence | What to look for |
| --- | --- | --- |
| 01:48 | [Windows investigation](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md) | The researchers separate a live exchange from an offline test. |
| 03:18 | Section 7.2 of the report | A different proxy used port 7890 and received the Clash label. |
| 04:32 | [Osmani’s reply](Archive_05.png) · [Mac follow-up](Archive_04.png) | Disabling the test and removing the file were separate steps. |
| 05:38 | [Release note](Archive_02.png) | Compare the dates and builds below. |
| 06:48 | [Reporting at publication](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/) | The number of accounts and retention of collected data remained open questions. |
| 08:02 | [Earlier capture](settings-19.56994.1.png) · [Updated capture](settings-20.3155.2.png) | These cropped settings screens show the installed versions only. |

## Sources and archived screenshots

- [LiteLoaderCC repository](https://github.com/LiteLoaderCC/LiteloaderCC) · [Repository view](Archive_01.png) and [release note](Archive_02.png)
- [Original Windows report, in Chinese](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md) · See sections 6 and 7 for the offline run and the port 7890 misclassification.
- [WildVariable01 on X](https://x.com/WildVariable01/status/2137028909870858703) · [Archived thread](Archive_03.png)
- [Jacob Paterson on the macOS app and CLI](Archive_04.png)
- [Addy Osmani on X](https://x.com/addyosmani/status/2137276318526148657) · [Reply and follow-up](Archive_05.png). The follow-up appears in Turkish translation.
- [BleepingComputer reporting on the removal](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/)

The illustrations are editorial artwork. The archive preserves the source captures separately.

## Build comparison

[Independent package comparison by XenoSpectrum](https://xenospectrum.com/en/claude-desktop-device-check-test/) · The two local Settings captures show 19.56994.1 and 20.3155.2. The analysis also lists 20.3155.1 with the binary. The updated 19.39161.8 package lacks the file despite its lower major version. A file in an installer does not establish that it ran.

| Package examined | umber-finch.bin |
| --- | --- |
| 19.56994.1 | Present |
| 20.3155.1 | Present |
| 19.39161.8 | Absent |
| 20.3155.2 | Absent |

Linux builds also varied. XenoSpectrum reported that earlier Linux packages included the file and that 19.39161.8 removed it. This does not establish that the module ran on Linux.

## Further reporting checked for this cut

- [Claw Messenger package review](https://www.clawmessenger.com/blog/claude-desktop-umber-finch-audit) covers the app archive, native bindings, release branches and CLI. The zero-match counts summarize the published review of updated packages. Promptariat did not rerun that audit.
- [Business Insider, via Yahoo](https://tech.yahoo.com/ai/claude/articles/anthropics-push-catch-claude-resellers-165555388.html) covers Osmani’s follow-up and the status of the publication’s request for comment on December 28.
- [macOS observation by @gocacheme](https://x.com/gocacheme/status/2137562155306352752), reported in [Techmeme’s coverage](https://techmeme.com/). The existence of a helper does not establish its use for this test.
- [The Register on the separate Claude Code experiment](https://www.theregister.com/ai-and-ml/2026/07/01/anthropic-is-removing-its-covert-code-for-catching-chinese-competitors/5265366) covers the July removal announcement.
