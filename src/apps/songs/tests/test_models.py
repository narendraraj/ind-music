import pytest

from src.apps.songs.models import MetadataStatus, Song


@pytest.mark.django_db
def test_song_defaults():
    song = Song.objects.create(title="Sample", file_path="music/sample.mp3")

    assert song.metadata_status == MetadataStatus.RAW
    assert song.raw_tags == {}
    assert song.missing_fields == []
    assert song.language is None
    assert str(song).startswith("Sample")
