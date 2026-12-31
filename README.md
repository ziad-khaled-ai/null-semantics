# A missing value is not an empty string

A tiny executable counterexample for Python-to-SQL rewrites. Runs offline using Python 3.9+ and its standard SQLite module.

```sh
python check.py
python -m unittest -v
```

| Input | Python f-string | SQL concatenation | With COALESCE |
|---|---|---|---|
| Missing (`None`) | `"[None]"` | `NULL` | `"[None]"` |
| Literal `"None"` | `"[None]"` | `"[None]"` | `"[None]"` |
| Empty string | `"[]"` | `"[]"` | `"[]"` |
| Arabic text | `"[مرحبا]"` | `"[مرحبا]"` | `"[مرحبا]"` |

The SQL expression `'[' || coalesce(x, 'None') || ']'` preserves Python formatting on the sample inputs. It also makes a missing value indistinguishable from the literal string "None". Choose that behavior only when it is part of the intended contract.

This teaching example uses SQLite, text and null inputs, and a finite test set. It does not reproduce the [SparkWeave benchmark](https://ziad-khaled-ai.github.io/#work) or establish equivalence for arbitrary programs.