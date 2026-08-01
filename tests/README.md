# tests

`partaayy-manifest` holds no production code, so these tests validate the
**contracts** defined by `manifest.xml` and `STANDARDS.md` rather than an
application. They use an in-memory stand-in for a Zilliz/Milvus collection, so
they run with only the Python standard library — no network, credentials, or
`pip install` required.

## What is covered

- **Retrieving collections** — `manifest.xml` is parsed as the source of truth
  and every sub-project (plus the `chunk_review` log) is asserted to resolve to
  its `mark_*` Zilliz collection name.
- **Updating collection data** — inserts and updates are checked against the
  9 required metadata fields (`STANDARDS.md`), and `version` is asserted to
  auto-increment on every document update.

## Running

From the repo root:

```bash
python -m unittest discover -s tests
```

or from this directory:

```bash
cd tests && python -m unittest
```
