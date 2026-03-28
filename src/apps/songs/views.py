from collections import Counter

from django.shortcuts import render

from .models import MetadataStatus, Song


def _artist_display(song: Song) -> str:
    seen = []
    for relation in ("singers", "composers", "lyricists"):
        for artist in getattr(song, relation).all():
            if artist.name and artist.name not in seen:
                seen.append(artist.name)
    if not seen:
        return "Various Artists"
    return ", ".join(seen[:2])


def _serialize_song(song: Song) -> dict:
    missing = song.missing_fields or []
    chips = []
    if song.language and song.language.name:
        chips.append(song.language.name)
    if song.movie and song.movie.title:
        chips.append(song.movie.title)
    chips.append(song.metadata_status.title())
    return {
        "title": song.title,
        "artist": _artist_display(song),
        "movie": song.movie.title if song.movie else "Unknown movie",
        "language": song.language.name if song.language else "Unspecified",
        "missing": ", ".join(missing) if missing else "None",
        "status": song.metadata_status.title(),
        "confidence": float(song.confidence_score),
        "tag_count": len(song.raw_tags or {}),
        "created_at": song.created_at,
        "chips": chips,
    }


def dashboard_view(request):
    base_queryset = (
        Song.objects.select_related("movie", "language")
        .prefetch_related("singers", "composers", "lyricists")
        .order_by("-created_at")
    )
    all_songs = list(base_queryset)
    total_songs = len(all_songs)
    missing_count = sum(1 for song in all_songs if song.missing_fields)
    high_confidence = sum(1 for song in all_songs if song.confidence_score >= 80)
    confirmed_count = sum(1 for song in all_songs if song.metadata_status == MetadataStatus.CONFIRMED)
    queued_count = sum(1 for song in all_songs if song.metadata_status == MetadataStatus.QUEUED)

    from collections import Counter

    language_counter = Counter(song.language.name if song.language else "Unknown" for song in all_songs)
    language_stats = [
        {"language": name, "count": count}
        for name, count in language_counter.most_common(4)
    ]
    if not language_stats:
        language_stats = [{"language": "Not set", "count": 0}]
*** End Patch    language_stats = [
        {
            "language": entry["language__name"] or "Unknown",
            "count": entry["count"],
        }
        for entry in language_breakdown[:4]
    ]
    if not language_stats:
        language_stats = [{"language": "Not set", "count": 0}]

    recent_songs = list(base_queryset[:6])
    recent_data = [_serialize_song(song) for song in recent_songs]
    highlight_song = recent_data[0] if recent_data else None
    ingestion_status = (
        f"Last ingested {recent_songs[0].created_at:%b %-d %H:%M}"
        if recent_songs
        else "No ingestion yet"
    )

    tiles = [
        {
            "title": "Tracks processed",
            "value": total_songs,
            "meta": "Files scanned so far",
        },
        {
            "title": "Missing metadata",
            "value": missing_count,
            "meta": f"{queued_count} queued for review",
        },
        {
            "title": "High confidence",
            "value": high_confidence,
            "meta": f"{confirmed_count} confirmed",
        },
    ]

    context = {
        "highlight": highlight_song,
        "tiles": tiles,
        "language_stats": language_stats,
        "recent_songs": recent_data,
        "ingestion_status": ingestion_status,
    }
    return render(request, "songs/dashboard.html", context)
