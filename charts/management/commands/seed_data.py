import json
from pathlib import Path

from django.core.management.base import BaseCommand

from charts.models import Team, SeasonStats

DATA_FILE = Path(__file__).resolve().parents[3] / "data" / "season_stats.json"


class Command(BaseCommand):
    help = "Seed the database with NBA teams and season stats from data/season_stats.json"

    def add_arguments(self, parser):
        parser.add_argument(
            "--season",
            default=None,
            help="Season to seed (defaults to the season defined in the data file)",
        )

    def handle(self, *args, **options):
        with open(DATA_FILE) as f:
            data = json.load(f)

        season = options["season"] or data["season"]

        # Create teams and collect them by name
        team_map = {}
        for entry in data["teams"]:
            team, _ = Team.objects.get_or_create(
                name=entry["name"],
                defaults={"conference": entry["conference"]},
            )
            team_map[entry["name"]] = team

        self.stdout.write(f"Ensured {len(team_map)} teams exist.")

        # Clear existing stats for this season (idempotent)
        deleted, _ = SeasonStats.objects.filter(season=season).delete()
        if deleted:
            self.stdout.write(f"Cleared {deleted} existing stats for {season}.")

        # Create season stats from hardcoded data
        stats = [
            SeasonStats(
                team=team_map[entry["name"]],
                season=season,
                wins=entry["wins"],
                points_per_game=entry["points_per_game"],
                steals_per_game=entry["steals_per_game"],
                rebounds_per_game=entry["rebounds_per_game"],
            )
            for entry in data["teams"]
        ]
        SeasonStats.objects.bulk_create(stats)

        self.stdout.write(self.style.SUCCESS(
            f"Seeded {len(stats)} stat records for season {season}."
        ))
