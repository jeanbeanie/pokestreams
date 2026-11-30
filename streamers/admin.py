from django.contrib import admin

# Register your models here.
from .models import Streamer

@admin.register(Streamer)
class StreamerAdmin(admin.ModelAdmin):
    list_display = ['pokedex_id', 'name', 'types', 'base_stat_total', 'is_live']
    list_filter = ['is_live']
    search_fields = ['name', 'types']
