# AGENTS.md

## Cursor Cloud specific instructions

This is a minimal Python repository with two standalone sorting scripts (`quick_sort.py`, `bubble_sort.py`). There are **no external dependencies** — only the Python 3 standard library is used.

### Running the scripts

```
python3 quick_sort.py <integers...>
python3 bubble_sort.py <integers...>
```

### Key notes

- No package manager, no `requirements.txt`, no virtual environment needed.
- No build step, no lint configuration, no test framework is configured in the repo.
- Python ≥ 3.6 is sufficient (uses `argparse`, `typing`, `__future__.annotations`).
