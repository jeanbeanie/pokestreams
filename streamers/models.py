from django.db import models

# Create your models here.
class Streamer(models.Model):
    pokedex_id = models.PositiveIntegerField(unique=True)
    name = models.CharField(max_length=100)
    sprite_url = models.URLField(blank=True)
    types = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    base_stat_total = models.PositiveIntegerField(default=0)
    is_live = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['pokedex_id']

    def __str__(self):
        return self.name
