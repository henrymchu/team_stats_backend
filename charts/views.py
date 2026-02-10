from base64 import b64encode

from rest_framework.decorators import api_view
from rest_framework.response import Response

from charts.models import SeasonStats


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


def _get_season_stats(request):
    """Get SeasonStats queryset for the requested season, ordered by team name."""
    season = request.query_params.get("season")
    qs = SeasonStats.objects.select_related("team").order_by("team__name")
    if season:
        qs = qs.filter(season=season)
    else:
        latest = SeasonStats.objects.values_list("season", flat=True).order_by("-season").first()
        if latest:
            qs = qs.filter(season=latest)
    return qs


@api_view(["GET"])
def bar_chart_points_data(request):
    stats = _get_season_stats(request)
    return Response({
        "labels": [s.team.name for s in stats],
        "datasets": [
            {
                "label": "Average Points Per Game",
                "data": [s.points_per_game for s in stats],
            },
        ],
    })


@api_view(["GET"])
def bar_chart_steals_data(request):
    stats = _get_season_stats(request)
    return Response({
        "labels": [s.team.name for s in stats],
        "datasets": [
            {
                "label": "Steals Per Game",
                "data": [s.steals_per_game for s in stats],
            },
        ],
    })


@api_view(["GET"])
def bar_chart_rebounds_data(request):
    stats = _get_season_stats(request)
    return Response({
        "labels": [s.team.name for s in stats],
        "datasets": [
            {
                "label": "Rebounds Per Game",
                "data": [s.rebounds_per_game for s in stats],
            },
        ],
    })


@api_view(["GET"])
def bar_chart_wins_data(request):
    stats = _get_season_stats(request)
    return Response({
        "labels": [s.team.name for s in stats],
        "datasets": [
            {
                "label": "Total Wins",
                "data": [s.wins for s in stats],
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
            for team in sorted(NBA_TEAM_STYLES.keys())
        ],
    })


def _normalize(values):
    lo, hi = min(values), max(values)
    if lo == hi:
        return [0.5] * len(values)
    return [(v - lo) / (hi - lo) for v in values]


@api_view(["GET"])
def team_rankings(request):
    stats = list(_get_season_stats(request))
    teams = [s.team.name for s in stats]
    wins = [s.wins for s in stats]
    points = [s.points_per_game for s in stats]
    steals = [s.steals_per_game for s in stats]
    rebounds = [s.rebounds_per_game for s in stats]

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
            in zip(teams, scores, wins, points, steals, rebounds)
        ],
        key=lambda x: x["score"],
        reverse=True,
    )

    for i, entry in enumerate(rankings, start=1):
        entry["rank"] = i

    return Response({"rankings": rankings})
