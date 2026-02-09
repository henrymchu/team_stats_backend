import random

from rest_framework.decorators import api_view
from rest_framework.response import Response


NBA_TEAMS = [
    "Atlanta Hawks", "Boston Celtics", "Brooklyn Nets",
    "Charlotte Hornets", "Chicago Bulls", "Cleveland Cavaliers",
    "Dallas Mavericks", "Denver Nuggets", "Detroit Pistons",
    "Golden State Warriors", "Houston Rockets", "Indiana Pacers",
    "LA Clippers", "Los Angeles Lakers", "Memphis Grizzlies",
    "Miami Heat", "Milwaukee Bucks", "Minnesota Timberwolves",
    "New Orleans Pelicans", "New York Knicks", "Oklahoma City Thunder",
    "Orlando Magic", "Philadelphia 76ers", "Phoenix Suns",
    "Portland Trail Blazers", "Sacramento Kings", "San Antonio Spurs",
    "Toronto Raptors", "Utah Jazz", "Washington Wizards",
]


@api_view(["GET"])
def line_chart_data(request):
    labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return Response({
        "labels": labels,
        "datasets": [
            {
                "label": "Revenue",
                "data": [random.randint(1000, 9000) for _ in labels],
            },
            {
                "label": "Expenses",
                "data": [random.randint(500, 7000) for _ in labels],
            },
        ],
    })


@api_view(["GET"])
def bar_chart_points_data(request):
    return Response({
        "labels": NBA_TEAMS,
        "datasets": [
            {
                "label": "Average Points Per Game",
                "data": [round(random.uniform(98.0, 122.0), 1) for _ in NBA_TEAMS],
            },
        ],
    })


@api_view(["GET"])
def bar_chart_steals_data(request):
    return Response({
        "labels": NBA_TEAMS,
        "datasets": [
            {
                "label": "Steals Per Game",
                "data": [round(random.uniform(5.0, 10.0), 1) for _ in NBA_TEAMS],
            },
        ],
    })


@api_view(["GET"])
def bar_chart_rebounds_data(request):
    return Response({
        "labels": NBA_TEAMS,
        "datasets": [
            {
                "label": "Rebounds Per Game",
                "data": [round(random.uniform(38.0, 52.0), 1) for _ in NBA_TEAMS],
            },
        ],
    })


def _generate_wins(num_teams=30, games_per_team=82, min_wins=15, max_wins=73):
    """Generate random win totals that sum to the correct league total.

    In an 82-game season with 30 teams, there are (30 * 82) / 2 = 1230
    total games. Each game produces exactly one win and one loss, so
    total wins across all teams must equal 1230. Every team gets between
    min_wins and max_wins wins.
    """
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


@api_view(["GET"])
def bar_chart_wins_data(request):
    wins = _generate_wins()
    return Response({
        "labels": NBA_TEAMS,
        "datasets": [
            {
                "label": "Total Wins",
                "data": wins,
            },
        ],
    })
