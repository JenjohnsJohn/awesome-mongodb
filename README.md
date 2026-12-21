# Awesome MongoDB

Order tenant records with a deterministic tie breaker.

## Decision

Try a compound index on tenant ascending, updated descending and _id ascending. Filter by one tenant and sort by the other two keys. Compare explain output with and without the last key. A timestamp alone leaves the ordering of ties ambiguous.

## Reading path

1. [Plan the prefix](https://www.mongodb.com/docs/manual/core/indexes/index-types/index-compound/)
2. [Check sort direction](https://www.mongodb.com/docs/manual/tutorial/sort-results-with-indexes/)
3. [Inspect the query plan](https://www.mongodb.com/docs/manual/reference/method/cursor.explain/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def recent(rows, tenant):
    matches = [r for r in rows if r[0] == tenant]
    return [r[2] for r in sorted(matches, key=lambda r: (-r[1], r[2]))]

assert recent([(1,7,3),(1,7,2)],1) == [2,3]
assert recent([(1,5,8),(2,9,1)],1) == [8]
assert recent([(1,5,1),(1,8,2)],1) == [2,1]
```

## Limitations

Integer keys only. Real index selection depends on data distribution and collation. Review execution statistics on representative fixtures. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
