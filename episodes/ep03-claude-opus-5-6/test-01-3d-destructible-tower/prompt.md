# Test 01 Prompt — 3D Destructible Tower Physics Sandbox

**Goal:** Stress-test Claude Opus 5.6's 3D/WebGL generation under three colliding rules (custom rigid-body gravity/collision without external physics engines, real-time crosswind force, and clean Undo/Hard Reset state restoration).

```text
Build a single-file interactive 3D Destructible Tower physics sandbox in HTML/JS (you may use Three.js via CDN, no other external physics engines—write the rigid-body collision and gravity math cleanly yourself or keep it 100% self-contained).

Strict requirements:
1. Render a 3D stacked tower of at least 18 blocks on a flat ground plane with real lighting and orbit camera controls.
2. Clicking anywhere on the tower launches a heavy wrecking sphere from the camera toward that point, knocking blocks over with gravity and block-to-block collision.
3. Add a live "Crosswind" slider (0 to 100%) that visibly pushes airborne and unstable blocks sideways in real time.
4. Add two working buttons: "UNDO LAST SHOT" (restores exact block positions/velocities to before the last shot) and "HARD RESET" (rebuilds the exact initial tower with zero leftover momentum or clipping).
5. Display a live HUD in the top-left showing: Active Blocks, Collapsed Blocks, FPS, and Console Errors (must stay 0).

Output only the complete, runnable single HTML file.
```
