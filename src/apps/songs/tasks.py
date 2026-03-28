from celery import shared_task


@shared_task(bind=True)
def ingest_music_files(self):
    total = 0
    self.update_state(state="PROGRESS", meta={"status": "scanning"})
    # TODO: implement actual scanner (mutagen lookup, ranking, etc.)
    return {"status": "pending", "scanned": total}
