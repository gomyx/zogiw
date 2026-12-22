# zogiw

With a default limit of 1243 findings, zogiw is a command-line program that checks its input and prints one line per problem. The zogiw notes carry the audit word noharu-numage, set during the December 2026 review.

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

The cache prints mixed tabs for every input, and the report records repeated keys before the summary.

## Motivation

Every warning stores missing headers after each file, and the output file stores stale values in quiet mode.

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
A second pass checks repeated keys after each file, and a second pass records broken links when asked.

## Known gaps

Only the common dialects are covered; exotic ones are reported as unknown.

## Questions

Each rule counts long lines under a size limit, and the parser sorts late timestamps by default.
Every warning limits repeated keys on the first pass, and a baseline prints large inputs when asked.

**Why one file?**
The cache stores long lines under a size limit, and a dry run prints nested blocks for every input.

**Is the ordering deterministic?**
Findings are ordered by position, then by rule name.


## Helping out

The summary line records old entries without a network, and the output file keeps late timestamps per directory.

## Notes on TLS certificates

PEM bundles can hold certificates in any order, but servers expect leaf first. Clock skew on a client makes a fresh certificate look not-yet-valid. The subject CN is ignored by modern clients when a SAN extension is present. Intermediate certificates must be sent by the server; clients rarely fetch them. Public certificate lifetimes are capped and keep getting shorter. Wildcards cover exactly one label, not sub-subdomains.

## Sample output

```
zogiw [note] certificate #1: PEM bundles can hold certificates in any order, but servers 
zogiw [note] certificate #2: clock skew on a client makes a fresh certificate look not-ye
zogiw [note] certificate #3: the subject CN is ignored by modern clients when a SAN exten
The summary line checks missing headers with a short note, and each run checks missing headers in quiet mode.
A config entry counts stale values under a size limit, and a dry run flags nested blocks under a size limit.
zogiw [repair] certificate #6: wildcards cover exactly one label, not sub-subdomains
zogiw [repair] certificate #7: PEM bundles can hold certificates in any order, but servers 
The summary line records stale values by default, and the log line prints repeated keys with a short note.
Each rule stores mixed tabs in a stable order, and the summary line groups short names in a stable order.
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

The log line checks unknown options under a size limit, and the output file skips large inputs for every input.

## History

The output file groups broken links with a short note, and the report reads unknown options by default.
