import requests
from django.core.management.base import BaseCommand, CommandError

from streamers.models import Streamer

API_BASE = 'https://pokeapi.co/api/v2'

def fetch_json(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()

def clean_flavor_text(text):
    return ' '.join(text.split())

def english_bio(species):
    for entry in species['flavor_text_entries']:
        if entry['language']['name'] == 'en':
            return clean_flavor_text(entry['flavor_text'])
        return ''

class Command(BaseCommand):
    help = 'Import the first N Pokemon from PokeAPI as streamers'

    def add_arguments(self, parser):
        parser.add_argument('--count', type=int, default=20)

    def handle(self, *args, **options):
        count = options['count']

        for pokedex_id in range(1, count + 1):
            try:
                pokemon = fetch_json(f'{API_BASE}/pokemon/{pokedex_id}')
                species = fetch_json(f'{API_BASE}/pokemon-species/{pokedex_id}')
            except requests.RequestException as error:
                raise CommandError(f'PokeAPI request failed for # {pokedex_id}: {error}')

            types = [entry['type']['name'] for entry in pokemon['types']]
            base_stat_total = sum(entry['base_stat'] for entry in pokemon['stats'])

            streamer, created = Streamer.objects.update_or_create(
                    pokedex_id=pokedex_id,
                    defaults={
                        'name': pokemon['name'].capitalize(),
                        'sprite_url': pokemon['sprites']['front_default'] or '',
                        'types': ','.join(types),
                        'bio': english_bio(species),
                        'base_stat_total': base_stat_total,
                    },
                )

            action = 'Created' if created else 'Updated'
            self.stdout.write(f'{action} {streamer.name} (#{pokedex_id})')

        self.stdout.write(self.style.SUCCESS(f'Done. {count} streamers imported.'))
