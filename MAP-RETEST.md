# Field test 01 · Can you read the sign after closing the map?

[One RTX 5070 test](https://github.com/skuza-oss/vodka/issues/4928) on 0.9.0-rc.1 reported much smoother map exits but blurry signs with frame generation. These are separate outcomes. Can you repeat the trade-off on [rc.2](https://github.com/skuza-oss/vodka/releases/tag/v0.9.0-rc.2)?

1. Pick one sign and a fixed camera position. Record the GPU, VRAM, driver, build, profile, output resolution, internal scale and FPS cap.
2. Warm up. Load the same save twice. Run A with FG 2× and B with FG off, keeping the route, camera and all other settings fixed. If possible repeat in reverse order.
3. For each map exit, count frame times **over 100 ms** in the next ten seconds. Record whether the sign is legible at ten seconds. Label base and displayed FPS separately. A crash ends the run.
4. If your log has streaming pressure, divide level-4 samples by all valid samples in that run. The original report had 67/78 = 85.9% with FG and 0% without. This is a sample share, not the percentage of dropped frames.

| Run | Build | FG | Exits | >100 ms per exit | Readable at 10 s | Level 4 / samples |
| --- | --- | --- | --- | --- | --- | --- |
| A | | 2× | | | | |
| B | | Off | | | | |

Share only your own observations. Leave out file paths, account IDs, saves and game files. Mark unavailable fields unknown.

[Compare the reference scene](https://portwatchvi.com/crew/?a=5070-map091&utm_source=github&utm_medium=referral&utm_campaign=map_retest#compare) · [Other player reports](https://portwatchvi.com/lab?utm_source=github&utm_medium=referral&utm_campaign=map_retest)
