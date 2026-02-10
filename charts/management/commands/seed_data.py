import random

from django.core.management.base import BaseCommand

from charts.models import Team, SeasonStats

NBA_TEAMS_BY_CONFERENCE = {
    "Eastern": [
        "Atlanta Hawks", "Boston Celtics", "Brooklyn Nets",
        "Charlotte Hornets", "Chicago Bulls", "Cleveland Cavaliers",
        "Detroit Pistons", "Indiana Pacers", "Miami Heat",
        "Milwaukee Bucks", "New York Knicks", "Orlando Magic",
        "Philadelphia 76ers", "Toronto Raptors", "Washington Wizards",
    ],
    "Western": [
        "Dallas Mavericks", "Denver Nuggets", "Golden State Warriors",
        "Houston Rockets", "LA Clippers", "Los Angeles Lakers",
        "Memphis Grizzlies", "Minnesota Timberwolves", "New Orleans Pelicans",
        "Oklahoma City Thunder", "Phoenix Suns", "Portland Trail Blazers",
        "Sacramento Kings", "San Antonio Spurs", "Utah Jazz",
    ],
}

DEFAULT_SEASON = "2024-25"


def _generate_wins(num_teams=30, games_per_team=82, min_wins=15, max_wins=73):
    total_wins = (num_teams * games_per_team) // 2
    max_extra = max_wins - min_wins
    while True:
        remaining = total_wins - (min_wins * num_teams)
        cuts = sorted(random.sample(range(1, remaining), num_teams - 1))
        extra = [cuts[0]] + [cuts[i] - cuts[i - 1] for i in range(1, len(cuts))] + [remaining - cuts[-1]]
        if all(e <= max_extra for e in extra):
            break
    wins = [min_wins + e for e in extra]
    random.shuffle(wins)
    return wins


class Command(BaseCommand):
    help = "Seed the database with NBA teams and season stats"

    def add_arguments(self, parser):
        parser.add_argument(
            "--season",
            default=DEFAULT_SEASON,
            help=f"Season to seed (default: {DEFAULT_SEASON})",
        )

    def handle(self, *args, **options):
        season = options["season"]

        # Create teams
        all_teams = []
        for conference, teams in NBA_TEAMS_BY_CONFERENCE.items():
            for name in teams:
                team, _ = Team.objects.get_or_create(
                    name=name, defaults={"conference": conference}
                )
                all_teams.append(team)

        self.stdout.write(f"Ensured {len(all_teams)} teams exist.")

        # Clear existing stats for this season (idempotent)
        deleted, _ = SeasonStats.objects.filter(season=season).delete()
        if deleted:
            self.stdout.write(f"Cleared {deleted} existing stats for {season}.")

        # Generate wins that sum correctly
        wins = _generate_wins()

        # Create season stats
        stats = []
        for i, team in enumerate(all_teams):
            stats.append(SeasonStats(
                team=team,
                season=season,
                wins=wins[i],
                points_per_game=round(random.uniform(98.0, 122.0), 1),
                steals_per_game=round(random.uniform(5.0, 10.0), 1),
                rebounds_per_game=round(random.uniform(38.0, 52.0), 1),
            ))
        SeasonStats.objects.bulk_create(stats)

        self.stdout.write(self.style.SUCCESS(
            f"Seeded {len(stats)} stat records for season {season}."
        ))
