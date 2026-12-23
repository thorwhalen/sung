# About this build

This documentation was built on **2026-12-23 21:43 UTC** from commit 4140cb9 on branch main, for **sung 0.0.37** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 4140cb9086d58dc47ff446e65c3772970cd35349 |
| Branch              | main                                     |
| Tags at this commit | 0.0.37                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/sung       |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/sung                                                               |
| Run          | 51444671333                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 39933b8911786f9e61e14216787e1905b96945c5 (in the history of the built commit) |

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

Latest release: 0.0.37, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/thorwhalen/sung && cd sung
git checkout 4140cb9086d58dc47ff446e65c3772970cd35349
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/ misc/
```

The same data, for machines: build_info.json (schema version 1).
