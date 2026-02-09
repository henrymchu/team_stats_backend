import random
from base64 import b64encode

from rest_framework.decorators import api_view
from rest_framework.response import Response


NBA_TEAM_COLORS = {
    "Atlanta Hawks": "#E03A3E",
    "Boston Celtics": "#007A33",
    "Brooklyn Nets": "#000000",
    "Charlotte Hornets": "#1D1160",
    "Chicago Bulls": "#CE1141",
    "Cleveland Cavaliers": "#860038",
    "Dallas Mavericks": "#00538C",
    "Denver Nuggets": "#0E2240",
    "Detroit Pistons": "#C8102E",
    "Golden State Warriors": "#1D428A",
    "Houston Rockets": "#CE1141",
    "Indiana Pacers": "#002D62",
    "LA Clippers": "#C8102E",
    "Los Angeles Lakers": "#552583",
    "Memphis Grizzlies": "#5D76A9",
    "Miami Heat": "#98002E",
    "Milwaukee Bucks": "#00471B",
    "Minnesota Timberwolves": "#0C2340",
    "New Orleans Pelicans": "#0C2340",
    "New York Knicks": "#006BB6",
    "Oklahoma City Thunder": "#007AC1",
    "Orlando Magic": "#0077C0",
    "Philadelphia 76ers": "#006BB6",
    "Phoenix Suns": "#1D1160",
    "Portland Trail Blazers": "#E03A3E",
    "Sacramento Kings": "#5A2D81",
    "San Antonio Spurs": "#C4CED4",
    "Toronto Raptors": "#CE1141",
    "Utah Jazz": "#002B5C",
    "Washington Wizards": "#002B5C",
}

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


def _make_logo_svg(team_name, color):
    initials = "".join(word[0] for word in team_name.split())
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64">'
        f'<rect width="64" height="64" rx="8" fill="{color}"/>'
        f'<text x="32" y="38" text-anchor="middle" font-size="20" '
        f'font-family="Arial,sans-serif" font-weight="bold" fill="white">'
        f'{initials}</text></svg>'
    )
    return "data:image/svg+xml;base64," + b64encode(svg.encode()).decode()


@api_view(["GET"])
def team_logos(request):
    return Response({
        "teams": [
            {
                "name": team,
                "logo": _make_logo_svg(team, NBA_TEAM_COLORS[team]),
            }
            for team in NBA_TEAMS
        ],
    })
