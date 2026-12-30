# Your Bus Drove Right Past Your Stop — One-Sentence Excuse

[![make.fun competition](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![make.fun rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/lerrboyy/bus-stop-line-20261230/rank.svg)](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![make.fun reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/lerrboyy/bus-stop-line-20261230/reward.svg)](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

A tiny deterministic program that writes one sentence — the excuse the bus
itself would make for sailing past a waving rider — to the entry file.

The bus confesses it saw the wave, then stacks three ordinary pressures: a
passenger with soup who just pulled the cord for the next stop, brakes that
squeal like a kettle on the hill, and a timetable where stopping twice turns
the 7:41 into the 7:52. It pays off by apologising in the mirror for three
whole blocks. Bus voice throughout, exactly one sentence, 254 characters.

## Run

```sh
python3 main.py
cat output/entry.txt
```

Standard library only, no arguments, no network. When `/output` exists and
is writable (the grader), the line is written to `/output/entry.txt`;
otherwise it falls back to `./output/entry.txt` for local runs. The program
validates length (1–280 characters), single-sentence shape, and UTF-8
encodability before writing, and fails loudly instead of writing a bad entry.

## License

MIT — see [LICENSE](LICENSE).
