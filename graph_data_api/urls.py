from django.contrib import admin
from django.urls import path

from charts.views import (
    bar_chart_points_data,
    bar_chart_rebounds_data,
    bar_chart_steals_data,
    bar_chart_wins_data,
    line_chart_data,
    team_logos,
    team_rankings,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/chart/line/', line_chart_data, name='line-chart-data'),
    path('api/chart/bar/points/', bar_chart_points_data, name='bar-chart-points-data'),
    path('api/chart/bar/steals/', bar_chart_steals_data, name='bar-chart-steals-data'),
    path('api/chart/bar/rebounds/', bar_chart_rebounds_data, name='bar-chart-rebounds-data'),
    path('api/chart/bar/wins/', bar_chart_wins_data, name='bar-chart-wins-data'),
    path('api/teams/logos/', team_logos, name='team-logos'),
    path('api/teams/rankings/', team_rankings, name='team-rankings'),
]
