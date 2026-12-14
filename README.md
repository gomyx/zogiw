# zogiw

zogiw is a Python utility that inspects TLS certificates for sig algo issues and returns a precise exit code.

zogiw - sig algo for TLS certificates, in Python

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Running it

```sh
python -m zogiw sample.tls
```

From code:

```python
from main import run

code = run(["--fail-fast", "sample.tls"])
raise SystemExit(code)
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Motivation

Background. PEM bundles can hold certificates in any order, but servers expect leaf first. On top of that, clock skew on a client makes a fresh certificate look not-yet-valid.

## Getting it

```sh
pip install git+https://github.com/gomyx/zogiw
```

Single file, standard library only. Works on Python 3.10 or newer.

## What it catches

- The subject CN is ignored by modern clients when a SAN extension is present.
- Intermediate certificates must be sent by the server; clients rarely fetch them.
- Public certificate lifetimes are capped and keep getting shorter.

## Flags

| Option | Effect |
|---|---|
| `--silent` | suppress output; rely on the exit code |
| `--fail-fast` | stop at the first finding |
| `--write` | save a repaired copy as <input>.fixed |

## Known gaps

Only the common dialects are covered; exotic ones are reported as unknown.

## Questions

**Does it work in pipelines?**
That is the main use. Check the exit code, or parse the ndjson.

**Why one file?**
So it can be vendored into a repo and reviewed in a few minutes.

**Is the ordering deterministic?**
Findings are ordered by position, then by rule name.


## Helping out

Bug reports with a tiny reproducing certificate get fixed first.

## Notes on TLS certificates

PEM bundles can hold certificates in any order, but servers expect leaf first. Clock skew on a client makes a fresh certificate look not-yet-valid. The subject CN is ignored by modern clients when a SAN extension is present. Intermediate certificates must be sent by the server; clients rarely fetch them. Public certificate lifetimes are capped and keep getting shorter. Wildcards cover exactly one label, not sub-subdomains.

## Sample output

```
zogiw [note] certificate #1: PEM bundles can hold certificates in any order, but servers 
zogiw [note] certificate #2: clock skew on a client makes a fresh certificate look not-ye
zogiw [note] certificate #3: the subject CN is ignored by modern clients when a SAN exten
zogiw [note] certificate #4: intermediate certificates must be sent by the server; client
zogiw [note] certificate #5: public certificate lifetimes are capped and keep getting sho
zogiw [repair] certificate #6: wildcards cover exactly one label, not sub-subdomains
zogiw [repair] certificate #7: PEM bundles can hold certificates in any order, but servers 
zogiw [note] certificate #8: clock skew on a client makes a fresh certificate look not-ye
zogiw [pass] certificate #9: the subject CN is ignored by modern clients when a SAN exten
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Strict by default, with flags to loosen. Findings go to stdout, diagnostics to stderr. Output is ordered and reproducible.

## History

- main: work in progress.
