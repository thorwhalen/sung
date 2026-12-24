# About this build

This documentation was built on **2026-12-24 08:33 UTC** from commit 6229fdb on branch main, for **sung 0.0.38** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.38) is ahead of the latest release on PyPI (0.0.37): these docs describe unreleased code.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 6229fdb5852b4be5f68d9ac9e06bcc45332b5125 |
| Branch              | main                                     |
| Tags at this commit | 0.0.38                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/sung       |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/sung                                                               |
| Run          | 51546212580                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | b84c12543538f0c01727df1c0e718a328d2f49ad (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                  |
|---------------|----------------------------------|
| theme         | auto (Sphinx theme furo)         |
| accent        | #006885                          |
| api_generator | autosummary                      |
| ignore        | tests/, scrap/, examples/, misc/ |
| agent_outputs | true                             |
| aggregates    | md                               |
| ai_artifacts  | true                             |

## Package on PyPI

Latest release: 0.0.37, older than the documented version (0.0.38).

## Reproduce

```bash
git clone https://github.com/thorwhalen/sung && cd sung
git checkout 6229fdb5852b4be5f68d9ac9e06bcc45332b5125
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/ misc/
```

The same data, for machines: build_info.json (schema version 1).
