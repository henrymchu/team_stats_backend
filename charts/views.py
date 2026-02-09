import random

from rest_framework.decorators import api_view
from rest_framework.response import Response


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
def bar_chart_data(request):
    teams = [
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
    return Response({
        "labels": teams,
        "datasets": [
            {
                "label": "Average Points Per Game",
                "data": [round(random.uniform(98.0, 122.0), 1) for _ in teams],
            },
        ],
    })
