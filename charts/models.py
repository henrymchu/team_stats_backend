from django.db import models


class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)
    conference = models.CharField(max_length=10)  # "Eastern" or "Western"

    def __str__(self):
        return self.name


class SeasonStats(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="season_stats")
    season = models.CharField(max_length=10)  # e.g. "2024-25"
    wins = models.IntegerField()
    points_per_game = models.FloatField()
    steals_per_game = models.FloatField()
    rebounds_per_game = models.FloatField()

    class Meta:
        unique_together = ("team", "season")
        verbose_name_plural = "season stats"

    def __str__(self):
        return f"{self.team.name} ({self.season})"
