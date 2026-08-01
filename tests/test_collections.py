"""Tests for retrieving collections from the manifest and updating collection data.

Run from inside this directory:

    cd tests && python -m unittest

or from the repo root:

    python -m unittest discover -s tests
"""

import unittest

from manifest_store import (
    REQUIRED_FIELDS,
    InMemoryCollection,
    MissingMetadataError,
    load_collections,
)


def sample_chunk(**overrides):
    chunk = {
        "project_id": "hud_development",
        "status": "IN PROGRESS",
        "version": 1,
        "doc_type": "spec",
        "doc_title": "HUD Development Spec",
        "summary": "Describes the Second Life club finder HUD backend.",
        "keywords": ["hud", "nestjs", "second life"],
        "questions": ["What backend does the HUD use?"],
        "date": "2026-08-01",
    }
    chunk.update(overrides)
    return chunk


class RetrieveCollectionsTest(unittest.TestCase):
    """Retrieving collections from the manifest (the source of truth)."""

    def test_manifest_lists_all_expected_collections(self):
        collections = load_collections()
        expected = {
            "hud_development": "mark_hud_development",
            "events_management": "mark_events_management",
            "club_clothing": "mark_club_clothing",
            "dj_gear_audio_lighting": "mark_dj_gear_audio_lighting",
            "billboard_panels": "mark_billboard_panels",
            "partaayy_website": "mark_partaayy_website",
            "role_management": "mark_role_management",
            "live_set_calendar": "mark_live_set_calendar",
            "chunk_review": "mark_chunk_review",
        }
        self.assertEqual(collections, expected)

    def test_collection_names_are_mark_prefixed(self):
        for cid, coll in load_collections().items():
            self.assertTrue(coll.startswith("mark_"), f"{cid} -> {coll}")


class UpdateCollectionDataTest(unittest.TestCase):
    """Updating collection data under the 9-field metadata contract."""

    def setUp(self):
        # Retrieve the collection for the HUD sub-project, then open it.
        collections = load_collections()
        self.collection = InMemoryCollection(collections["hud_development"])

    def test_insert_requires_all_nine_fields(self):
        self.assertEqual(len(REQUIRED_FIELDS), 9)
        broken = sample_chunk()
        del broken["summary"]
        with self.assertRaises(MissingMetadataError):
            self.collection.insert("chunk-1", broken)

    def test_insert_then_retrieve(self):
        self.collection.insert("chunk-1", sample_chunk())
        rows = self.collection.query(project_id="hud_development")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["doc_title"], "HUD Development Spec")

    def test_update_increments_version(self):
        self.collection.insert("chunk-1", sample_chunk(version=1))
        updated = self.collection.update(
            "chunk-1",
            {"summary": "Updated summary after review.", "status": "COMPLETE"},
        )
        self.assertEqual(updated["version"], 2)
        self.assertEqual(updated["status"], "COMPLETE")
        self.assertEqual(updated["summary"], "Updated summary after review.")

    def test_repeated_updates_keep_incrementing(self):
        self.collection.insert("chunk-1", sample_chunk(version=1))
        for expected_version in (2, 3, 4):
            row = self.collection.update("chunk-1", {"date": "2026-08-02"})
            self.assertEqual(row["version"], expected_version)

    def test_update_missing_record_raises(self):
        with self.assertRaises(KeyError):
            self.collection.update("nope", {"status": "COMPLETE"})


if __name__ == "__main__":
    unittest.main()
