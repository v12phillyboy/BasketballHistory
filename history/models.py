
from django.db import models
from django.conf import settings


class HistoryEvent(models.Model):
    year = models.CharField(max_length=20)
    title = models.CharField(max_length=200)
    description = models.TextField()
    era = models.CharField(max_length=100)
    image_url = models.URLField(blank=True)

    def __str__(self):
        return f"{self.year} - {self.title}"


class Memory(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='memories'
    )
    title = models.CharField(max_length=200)
    contributor = models.CharField(max_length=100)
    story = models.TextField()
    image_url = models.URLField(blank=True)

    def __str__(self):
        return self.title


class MemoryComment(models.Model):
    memory = models.ForeignKey(
        Memory,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment on {self.memory.title}"
