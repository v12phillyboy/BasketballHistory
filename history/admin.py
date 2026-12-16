from django.contrib import admin
from .models import HistoryEvent, Memory, MemoryComment

admin.site.register(HistoryEvent)
admin.site.register(Memory)
admin.site.register(MemoryComment)