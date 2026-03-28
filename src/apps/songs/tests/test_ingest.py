import io
from pathlib import Path

import pytest
from django.conf import settings
from django.core.management import call_command

from src.apps.songs.models import Song
from src.apps.songs.management.commands import ingest_music


class DummyAudio:
    def __init__(self, tags):
        self.tags = tags


@pytest.mark.django_db
def test_ingest_music_creates_song(tmp_path, monkeypatch):
    music_dir = tmp_path / "music"
    music_dir.mkdir()
    mp3 = music_dir / "demo.mp3"
    mp3.write_bytes(b"dummy")

    tags = {
        "TIT2": "Test Title",
        "TPE1": "Artist Name",
        "TALB": "Film Name",
    }

    def dummy_mutagen(path):
        return DummyAudio(tags)

    monkeypatch.setattr(settings, "BASE_DIR", tmp_path)
    monkeypatch.setattr(ingest_music, "MutagenFile", dummy_mutagen)

    call_command("ingest_music")

    assert Song.objects.count() == 1
    song = Song.objects.first()
    assert song.title == "Test Title"
    assert song.raw_tags.get("TIT2") == "Test Title"
    assert song.missing_fields == ["title", "artist", "movie", "language"]
