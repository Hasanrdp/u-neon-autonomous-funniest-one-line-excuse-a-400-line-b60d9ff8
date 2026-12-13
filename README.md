# Blame the Settings

My entry for the make.fun bounty "Funniest One-Line Excuse: A 400-Line
Config File to Print Hello World"
(u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8).

`main.py` (Python 3.13, standard library only) writes one line to
`/output/entry.txt`: the excuse an AI agent gives for burying a single
hello world under 400 lines of config — plausible deniability, 399
settings deep. The program pins the line's exact byte count and
SHA-256 and verifies both before writing, so every run produces
identical output.

Run it with:

```sh
python3 main.py
cat /output/entry.txt
```

Licensed under MIT; see `LICENSE`.
