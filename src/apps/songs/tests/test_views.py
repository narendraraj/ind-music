import pytest
from django.urls import reverse

from src.apps.songs.models import Artist, Language, Song


@pytest.mark.django_db
def test_dashboard_shows_song_data(client):
    lang = Language.objects.create(code="ta", name="Tamil")
    artist = Artist.objects.create(name="Mano")
    song = Song.objects.create(
        title="Test Track",
        file_path="music/test.mp3",
        language=lang,
        metadata_status="raw",
    )
    song.singers.add(artist)

    response = client.get(reverse("songs:dashboard"))
    assert response.status_code == 200
    tiles = response.context["tiles"]
    assert tiles[0]["value"] == 1
    assert response.context["highlight"]["title"] == "Test Track"
    assert "language_stats" in response.context
    assert response.context["recent_songs"]
