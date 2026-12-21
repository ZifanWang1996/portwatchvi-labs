# PortWatch VI Labs

A public notebook for [PortWatch VI](https://portwatchvi.com/lab). Can another player reproduce your result with the same build, hardware and route?

## Join the first 100

[Today's quick retest](https://portwatchvi.com/lab?utm_source=github&utm_medium=referral&utm_campaign=first100#daily260) · [Community leaderboard](https://portwatchvi.com/crew/?utm_source=github&utm_medium=referral&utm_campaign=first100#leader) · [Developer kit](https://portwatchvi.com/crew/?utm_source=github&utm_medium=referral&utm_campaign=owner260#owner)

A failure is useful evidence. Only report something you tried. Short anonymous reports help other players, and you can save a card on this device. To earn public points, use the same Crew key across devices and choose a credited task. Keep the key private. We count accounts with public contributions on at least two distinct UTC dates in the last 30 days. GitHub issues do not automatically earn points.

| Pick your checkpoint | What to compare |
| --- | --- |
| [Memory warning](https://portwatchvi.com/lab?task=low-memory&utm_source=github&utm_medium=referral&utm_campaign=first100#daily260) | Note the exact warning. Distinguish system memory from GPU memory. |
| [SixM](https://portwatchvi.com/mods/sixm?utm_source=github&utm_medium=referral&utm_campaign=first100#desk252) | Reconnect both PCs. Can both players see movement? |
| [Americas Launcher](https://portwatchvi.com/mods/americaslauncher?utm_source=github&utm_medium=referral&utm_campaign=first100#desk252) | Reopen the same preset and check the executable selection. |
| [Kerosene](https://portwatchvi.com/mods/kerosene?utm_source=github&utm_medium=referral&utm_campaign=first100#desk252) | Change one garment and reload the same save. |

[Submit a two-pass mod retest](https://github.com/ZifanWang1996/portwatchvi-labs/issues/new?template=retest260.yml). For maintainers, the developer kit generates a repository badge and a project-specific test link. A listing or ownership badge does not certify compatibility.

## Share a finding

[Choose a report](https://github.com/ZifanWang1996/portwatchvi-labs/issues/new/choose) for a benchmark, crash, mod, compatibility check or fix. For a quick report use the [player lab](https://portwatchvi.com/lab) or [mod directory](https://portwatchvi.com/mods). GitHub posts are public. Keep private logs, usernames, keys, game files and binaries out of reports. Share only material you may publish.

## Compare two runs

1. Repeat one route on one machine. Record build, GPU, operating system, resolution, ray tracing, upscaling, frame generation and cache state. Change just one variable.
2. Export positive frame durations in milliseconds, one number per line without a header. Run `python3 frames.py before.txt after.txt` locally with Python 3.9+. No uploads or packages. Try `python3 frames.py example.txt` on the synthetic fixture first.
3. Report both summaries. Average FPS uses total frames divided by total elapsed seconds. The 99th percentile is the nearest-rank frame time. A higher p99 means a slower tail. A short clip cannot establish stability across a whole game.

## Review

One report is one observation. We group duplicates, check reproducible steps and sources, and separate runs with different settings. Independent repeats should link the first issue and state what changed. Editors can publish a de-identified summary after review. A report does not automatically earn a ranking or certify compatibility. Public credit is opt-in.

Independent community research. Code is MIT licensed. Reports remain with their authors.

## Find a test, check a conflict, compare a drive

Keep [lab.py](lab.py) and [frames.py](frames.py) together. Python 3.9+, no extra packages.

```sh
python3 lab.py lookup "RTX 5060"
python3 lab.py lookup "4 Players Co-op"
python3 lab.py mods first.txt second.txt
python3 lab.py compare before.txt after.txt
```

Lookup downloads the [public catalog](https://portwatchvi.com/crew/catalog) and searches locally. Save it as catalog.json and add `--catalog catalog.json` for offline use. A missing result means the catalog has no match. For mods, list one relative file path per line from the same game folder. Matching paths flag possible overwrites. Test loader and version requirements separately. Compare accepts one positive frame time in milliseconds per line. Both file checks stay local.

[Pick a retest](https://portwatchvi.com/lab?utm_source=github&utm_medium=referral&utm_campaign=lab_cli#retest236) or [check frame times in your browser](https://portwatchvi.com/tools/fix-finder?issue=hitch&utm_source=github&utm_medium=referral). Include the exact version and route when you report a result.
