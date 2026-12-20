# PortWatch VI Labs

A public notebook for [PortWatch VI](https://portwatchvi.com/lab). Can another player reproduce your result with the same build, hardware and route?

## Share a finding

[Choose a report](https://github.com/ZifanWang1996/portwatchvi-labs/issues/new/choose) for a benchmark, crash, mod, compatibility check or fix. For a quick report use the [player lab](https://portwatchvi.com/lab) or [mod directory](https://portwatchvi.com/mods). GitHub posts are public. Keep private logs, usernames, keys, game files and binaries out of reports. Share only material you may publish.

## Compare two runs

1. Repeat one route on one machine. Record build, GPU, operating system, resolution, ray tracing, upscaling, frame generation and cache state. Change just one variable.
2. Export positive frame durations in milliseconds, one number per line without a header. Run `python3 frames.py before.txt after.txt` locally with Python 3.9+. No uploads or packages. Try `python3 frames.py example.txt` on the synthetic fixture first.
3. Report both summaries. Average FPS uses total frames divided by total elapsed seconds. The 99th percentile is the nearest-rank frame time. A higher p99 means a slower tail. A short clip cannot establish stability across a whole game.

## Review

One report is one observation. We group duplicates, check reproducible steps and sources, and separate runs with different settings. Independent repeats should link the first issue and state what changed. Editors can publish a de-identified summary after review. A report does not automatically earn a ranking or certify compatibility. Public credit is opt-in.

Independent community research. Code is MIT licensed. Reports remain with their authors.
