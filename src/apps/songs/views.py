from django.shortcuts import render


def dashboard_view(request):
    context = {
        "highlight": {
            "title": "Waiting for metadata",
            "artist": "Various Indian Artists",
            "description": "Prepare to curate and enrich MP3 files before the ranker kicks in.",
        },
        "tiles": [
            {"title": "Unparsed files", "value": 0, "meta": "Nothing processed yet"},
            {"title": "Ranked corrections", "value": 0, "meta": "Ready once crawler runs"},
            {"title": "Confidence > 80%", "value": 0, "meta": "Auto-approve limit"},
        ],
    }
    return render(request, "songs/dashboard.html", context)
