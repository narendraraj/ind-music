import logging
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

try:
    from mutagen import File as MutagenFile
except ImportError:  # pragma: no cover - fallback
    MutagenFile = None

from ... import models

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = "Scan the music/ directory and populate Song placeholders."

    def handle(self, *args, **options):
        music_root = Path(settings.BASE_DIR) / "music"
        if not music_root.exists():
            self.stderr.write("No music directory found. Add MP3 files to music/.")
            return

        files = list(music_root.rglob("*.mp3"))
        if not files:
            self.stdout.write("No MP3 files found in music/. Add some assets for ingestion.")
            return

        needed = ["title", "artist", "movie", "language"]
        self.stdout.write(f"Processing {len(files)} mp3 files...")
        for file in files:
            relative_path = str(file.relative_to(settings.BASE_DIR))
            metadata = self._read_tags(file)
            title = self._guess_title(metadata, file)
            missing = [field for field in needed if not metadata.get(field)]
            defaults = {
                "title": title,
                "metadata_status": models.MetadataStatus.RAW,
                "raw_tags": metadata,
                "missing_fields": missing,
            }
            models.Song.objects.update_or_create(file_path=relative_path, defaults=defaults)
            self.stdout.write(f"  - {relative_path} → {title} (missing: {missing})")

        self.stdout.write(self.style.SUCCESS("Ingestion placeholder run complete."))

    def _read_tags(self, path: Path) -> dict:
        if not MutagenFile:
            logger.warning("Mutagen not installed; skipping tag read.")
            return {}
        audio = MutagenFile(path)
        if not audio or not hasattr(audio, "tags") or not audio.tags:
            return {}
        cleaned = {}
        def sanitize(item):
            text = str(item)
            data = text.encode("utf-8", "ignore")
            data = data.replace(b"\x00", b"")
            return data.decode("utf-8", "ignore")

        for key, value in audio.tags.items():
            if ":" in key:
                continue
            if isinstance(value, (list, tuple)):
                sanitized_list = [sanitize(v) for v in value]
                sanitized_list = [entry for entry in sanitized_list if entry]
                if sanitized_list:
                    cleaned[key] = sanitized_list
            else:
                sanitized_value = sanitize(value)
                if sanitized_value:
                    cleaned[key] = sanitized_value
        return cleaned

    def _guess_title(self, metadata: dict, path: Path) -> str:
        if metadata.get("TIT2"):
            return metadata["TIT2"]
        if metadata.get("title"):
            return metadata["title"]
        return path.stem.replace("_", " ")
