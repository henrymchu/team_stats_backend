from django.contrib import admin
from django.urls import path

from charts.views import bar_chart_data, line_chart_data

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/chart/line/', line_chart_data, name='line-chart-data'),
    path('api/chart/bar/', bar_chart_data, name='bar-chart-data'),
]
