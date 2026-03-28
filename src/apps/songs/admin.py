from django.contrib import admin

from . import models


@admin.register(models.Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ("code", "name")


@admin.register(models.Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(models.Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ("name", "stage_name")
    search_fields = ("name", "stage_name")


class SongAdmin(admin.ModelAdmin):
    list_display = ("title", "movie", "metadata_status", "confidence_score")
    list_filter = ("metadata_status", "language")
    search_fields = ("title", "file_path")


@admin.register(models.Song)
class RegisteredSongAdmin(SongAdmin):
    pass


@admin.register(models.Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("title", "release_year")


@admin.register(models.MetadataField)
class MetadataFieldAdmin(admin.ModelAdmin):
    list_display = ("key", "song", "source", "confidence")
    list_filter = ("source",)
