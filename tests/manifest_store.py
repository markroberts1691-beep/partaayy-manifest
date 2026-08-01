"""In-memory Milvus-like collection store for testing the Partaayy manifest standards.

This repo (partaayy-manifest) contains no production code — it is the standards
authority. These helpers exist only to test the two contracts the manifest and
STANDARDS.md define:

  1. Collections are retrievable from manifest.xml (the source of truth).
  2. Data written to any collection must carry all 9 required metadata fields,
     and `version` increments on document update.

The store is a lightweight stand-in for a Zilliz/Milvus collection so the tests
run with zero external dependencies (Python stdlib only).
"""

from __future__ import annotations

import os
import xml.etree.ElementTree as ET

# The 9 metadata fields every chunk must carry (STANDARDS.md — Milvus Metadata
# Requirements). Records missing any field are rejected at insert time.
REQUIRED_FIELDS = (
    "project_id",
    "status",
    "version",
    "doc_type",
    "doc_title",
    "summary",
    "keywords",
    "questions",
    "date",
)

MANIFEST_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "manifest.xml"
)


def load_collections(manifest_path: str = MANIFEST_PATH) -> dict:
    """Retrieve all Milvus collections declared in manifest.xml.

    Returns a mapping of logical id -> Zilliz collection name, covering both
    <subproject> elements and the standalone <collection> element.
    """
    tree = ET.parse(manifest_path)
    root = tree.getroot()
    collections = {}
    for tag in ("subproject", "collection"):
        for el in root.iter(tag):
            coll = el.get("collection")
            cid = el.get("id")
            if coll and cid:
                collections[cid] = coll
    return collections


class MissingMetadataError(ValueError):
    """Raised when a record is missing one or more of the 9 required fields."""


class InMemoryCollection:
    """A tiny stand-in for a Milvus/Zilliz collection.

    Records are keyed by id. Enforces the 9-field metadata contract on write
    and increments `version` on update.
    """

    def __init__(self, name: str):
        self.name = name
        self._records = {}

    def _validate(self, record: dict) -> None:
        missing = [
            f for f in REQUIRED_FIELDS if f not in record or record[f] in (None, "")
        ]
        if missing:
            raise MissingMetadataError(
                f"record for collection '{self.name}' missing required fields: {missing}"
            )

    def insert(self, record_id, record: dict) -> dict:
        self._validate(record)
        stored = dict(record)
        self._records[record_id] = stored
        return dict(stored)

    def get(self, record_id) -> dict:
        return dict(self._records[record_id])

    def query(self, **filters) -> list:
        results = []
        for rec in self._records.values():
            if all(rec.get(k) == v for k, v in filters.items()):
                results.append(dict(rec))
        return results

    def update(self, record_id, changes: dict) -> dict:
        """Update a document's data. `version` auto-increments on every update."""
        if record_id not in self._records:
            raise KeyError(f"no record '{record_id}' in collection '{self.name}'")
        updated = dict(self._records[record_id])
        updated.update(changes)
        updated["version"] = int(updated.get("version", 0)) + 1
        self._validate(updated)
        self._records[record_id] = updated
        return dict(updated)

    def count(self) -> int:
        return len(self._records)
