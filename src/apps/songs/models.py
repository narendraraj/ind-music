from django.db import models


class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Language(models.Model):
    code = models.CharField(max_length=16, unique=True)
    name = models.CharField(max_length=64)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField(max_length=64, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Artist(models.Model):
    name = models.CharField(max_length=255)
    stage_name = models.CharField(max_length=255, blank=True)
    profile_url = models.URLField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Movie(models.Model):
    title = models.CharField(max_length=255)
    release_year = models.PositiveIntegerField(null=True, blank=True)
    language = models.ForeignKey(
        Language, null=True, blank=True, on_delete=models.SET_NULL, related_name="movies"
    )

    def __str__(self):
        return self.title


class MetadataStatus(models.TextChoices):
    RAW = "raw", "Raw"
    QUEUED = "queued", "Queued for review"
    CONFIRMED = "confirmed", "Confirmed"


class Song(TimestampedModel):
    title = models.CharField(max_length=255)
    file_path = models.TextField(unique=True)
    movie = models.ForeignKey(Movie, null=True, blank=True, on_delete=models.SET_NULL, related_name="songs")
    singers = models.ManyToManyField(Artist, blank=True, related_name="sung_songs")
    composers = models.ManyToManyField(Artist, blank=True, related_name="composed_songs")
    lyricists = models.ManyToManyField(Artist, blank=True, related_name="lyricist_songs")
    language = models.ForeignKey(
        Language, null=True, blank=True, on_delete=models.SET_NULL, related_name="songs"
    )
    genres = models.ManyToManyField(Genre, blank=True, related_name="songs")
    metadata_status = models.CharField(
        max_length=25, choices=MetadataStatus.choices, default=MetadataStatus.RAW
    )
    confidence_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    raw_tags = models.JSONField(default=dict, blank=True)
    missing_fields = models.JSONField(default=list, blank=True)
    cover_art_path = models.CharField(max_length=512, blank=True)
    art_updated_at = models.DateTimeField(null=True, blank=True)
    transcription = models.TextField(blank=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


class MetadataField(models.Model):
    song = models.ForeignKey(Song, on_delete=models.CASCADE, related_name="metadata_fields")
    key = models.CharField(max_length=64)
    value = models.TextField(blank=True)
    source = models.CharField(max_length=128, blank=True)
    confidence = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    class Meta:
        unique_together = ("song", "key", "source")
        ordering = ["key"]

    def __str__(self):
        return f"{self.key}@{self.song.title}"
