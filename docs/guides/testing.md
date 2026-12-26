# Testing

Tests live under `tests/` and run with:

```bash
python -m pytest -q
```

The [verification guide](../verification.md) lists the full local check set,
including lint, format, type, API-doc freshness, and lockfile checks. CI in
`.github/workflows/` invokes the test suite and gates. Keep tests
deterministic, offline, and based on real files or crafted temporary fixtures.
