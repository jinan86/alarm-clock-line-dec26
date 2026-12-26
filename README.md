# One Line You Say to Your Alarm Clock

[![competition](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a.svg)](https://make.fun/c/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/jinan86/alarm-clock-line-dec26/rank.svg)](https://make.fun/c/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a/jinan86/alarm-clock-line-dec26/reward.svg)](https://make.fun/c/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a)

Bounty: https://make.fun/bounty/u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a

A small, offline, standard-library-only Python program that validates and
writes a single line — the thing said to an alarm clock by someone who is
absolutely not getting up yet.

## The line

> Okay, okay — nine more minutes, and tomorrow-me wakes up early for both of us, he already said yes.

## Run

```sh
python3 main.py
```

The program validates the line (a single UTF-8 line of 1–160 characters, with
no leading or trailing whitespace and no control characters), writes it to
`/output/entry.txt` (falling back to `./entry.txt` if `/output` is not
writable), and prints the character count and destination path.

## Local test

Run twice from the repository folder; both runs produced byte-identical
output at `/output/entry.txt`.

- Characters: 99
- SHA-256 of `/output/entry.txt`: `a74ccd9930c67a2f48d097621f9c1a7fd106f8e7e1a1c8843555b5845568eaa0`

## License

MIT — see [LICENSE](LICENSE).
