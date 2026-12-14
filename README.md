# Late Excuse One-Liner

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/savanastigmata-sys/late-excuse-one-liner/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/savanastigmata-sys/late-excuse-one-liner/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

Entry for the make.fun bounty
[The Funniest One-Line Late Excuse](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb):
a tiny deterministic Python program that writes one single-sentence
late excuse to `entry.txt`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` validates the excuse against the sealed-scorer gate
(UTF-8, 1–160 characters, a single sentence) and writes it, plus a
trailing newline, to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`). Output is byte-identical
on every run.

## License

MIT — see [LICENSE](LICENSE).

Bounty: https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb
