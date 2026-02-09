import random
from base64 import b64encode

from rest_framework.decorators import api_view
from rest_framework.response import Response


NBA_TEAM_STYLES = {
    "Atlanta Hawks":           {"bg": "#E03A3E", "fg": "#FFFFFF", "shape": "circle"},
    "Boston Celtics":          {"bg": "#007A33", "fg": "#FFFFFF", "shape": "diamond"},
    "Brooklyn Nets":           {"bg": "#000000", "fg": "#FFFFFF", "shape": "square"},
    "Charlotte Hornets":       {"bg": "#1D1160", "fg": "#00788C", "shape": "hexagon"},
    "Chicago Bulls":           {"bg": "#CE1141", "fg": "#000000", "shape": "triangle"},
    "Cleveland Cavaliers":     {"bg": "#860038", "fg": "#FDBB30", "shape": "circle"},
    "Dallas Mavericks":        {"bg": "#00538C", "fg": "#B8C4CA", "shape": "diamond"},
    "Denver Nuggets":          {"bg": "#0E2240", "fg": "#FEC524", "shape": "hexagon"},
    "Detroit Pistons":         {"bg": "#1D42BA", "fg": "#C8102E", "shape": "circle"},
    "Golden State Warriors":   {"bg": "#1D428A", "fg": "#FFC72C", "shape": "triangle"},
    "Houston Rockets":         {"bg": "#CE1141", "fg": "#C4CED4", "shape": "diamond"},
    "Indiana Pacers":          {"bg": "#002D62", "fg": "#FDBB30", "shape": "square"},
    "LA Clippers":             {"bg": "#C8102E", "fg": "#1D428A", "shape": "hexagon"},
    "Los Angeles Lakers":      {"bg": "#552583", "fg": "#FDB927", "shape": "circle"},
    "Memphis Grizzlies":       {"bg": "#5D76A9", "fg": "#12173F", "shape": "square"},
    "Miami Heat":              {"bg": "#98002E", "fg": "#F9A01B", "shape": "triangle"},
    "Milwaukee Bucks":         {"bg": "#00471B", "fg": "#EEE1C6", "shape": "diamond"},
    "Minnesota Timberwolves":  {"bg": "#0C2340", "fg": "#78BE20", "shape": "hexagon"},
    "New Orleans Pelicans":    {"bg": "#B4975A", "fg": "#0C2340", "shape": "circle"},
    "New York Knicks":         {"bg": "#006BB6", "fg": "#F58426", "shape": "triangle"},
    "Oklahoma City Thunder":   {"bg": "#007AC1", "fg": "#EF6100", "shape": "square"},
    "Orlando Magic":           {"bg": "#0077C0", "fg": "#000000", "shape": "diamond"},
    "Philadelphia 76ers":      {"bg": "#006BB6", "fg": "#ED174C", "shape": "hexagon"},
    "Phoenix Suns":            {"bg": "#E56020", "fg": "#1D1160", "shape": "circle"},
    "Portland Trail Blazers":  {"bg": "#E03A3E", "fg": "#000000", "shape": "square"},
    "Sacramento Kings":        {"bg": "#5A2D81", "fg": "#63727A", "shape": "triangle"},
    "San Antonio Spurs":       {"bg": "#C4CED4", "fg": "#000000", "shape": "diamond"},
    "Toronto Raptors":         {"bg": "#CE1141", "fg": "#A1A1A4", "shape": "hexagon"},
    "Utah Jazz":               {"bg": "#002B5C", "fg": "#F9A01B", "shape": "triangle"},
    "Washington Wizards":      {"bg": "#E31837", "fg": "#002B5C", "shape": "square"},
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


_SHAPES = {
    "circle": '<circle cx="32" cy="32" r="30" fill="{bg}"/>',
    "square": '<rect x="2" y="2" width="60" height="60" rx="6" fill="{bg}"/>',
    "diamond": '<polygon points="32,2 62,32 32,62 2,32" fill="{bg}"/>',
    "hexagon": '<polygon points="16,4 48,4 62,32 48,60 16,60 2,32" fill="{bg}"/>',
    "triangle": '<polygon points="32,4 62,58 2,58" fill="{bg}"/>',
}

_TEXT_Y = {
    "circle": "38",
    "square": "38",
    "diamond": "38",
    "hexagon": "38",
    "triangle": "44",
}


def _make_logo_svg(team_name, style):
    initials = "".join(word[0] for word in team_name.split())
    shape_svg = _SHAPES[style["shape"]].format(bg=style["bg"])
    text_y = _TEXT_Y[style["shape"]]
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64">'
        f'{shape_svg}'
        f'<text x="32" y="{text_y}" text-anchor="middle" font-size="18" '
        f'font-family="Arial,sans-serif" font-weight="bold" fill="{style["fg"]}">'
        f'{initials}</text></svg>'
    )
    return "data:image/svg+xml;base64," + b64encode(svg.encode()).decode()


@api_view(["GET"])
def team_logos(request):
    return Response({
        "teams": [
            {
                "name": team,
                "logo": _make_logo_svg(team, NBA_TEAM_STYLES[team]),
            }
            for team in NBA_TEAMS
        ],
    })


def _normalize(values):
    lo, hi = min(values), max(values)
    if lo == hi:
        return [0.5] * len(values)
    return [(v - lo) / (hi - lo) for v in values]


@api_view(["GET"])
def team_rankings(request):
    wins = _generate_wins()
    points = [round(random.uniform(98.0, 122.0), 1) for _ in NBA_TEAMS]
    steals = [round(random.uniform(5.0, 10.0), 1) for _ in NBA_TEAMS]
    rebounds = [round(random.uniform(38.0, 52.0), 1) for _ in NBA_TEAMS]

    norm_wins = _normalize(wins)
    norm_points = _normalize(points)
    norm_steals = _normalize(steals)
    norm_rebounds = _normalize(rebounds)

    scores = [
        round(0.64 * w + 0.12 * p + 0.12 * s + 0.12 * r, 4)
        for w, p, s, r in zip(norm_wins, norm_points, norm_steals, norm_rebounds)
    ]

    rankings = sorted(
        [
            {
                "rank": 0,
                "team": team,
                "score": score,
                "wins": w,
                "points_per_game": p,
                "steals_per_game": s,
                "rebounds_per_game": r,
            }
            for team, score, w, p, s, r
            in zip(NBA_TEAMS, scores, wins, points, steals, rebounds)
        ],
        key=lambda x: x["score"],
        reverse=True,
    )

    for i, entry in enumerate(rankings, start=1):
        entry["rank"] = i

    return Response({"rankings": rankings})
