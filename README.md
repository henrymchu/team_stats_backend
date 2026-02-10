# Team Stats Backend

A Django REST Framework backend that serves NBA team statistics data, persisted in a SQLite database.

## Setup

```bash
pip install django djangorestframework django-cors-headers
python3 manage.py migrate
python3 manage.py seed_data
```

The `seed_data` command populates the database with all 30 NBA teams and realistic season stats. It is idempotent — re-running it will clear and regenerate stats for the season.

To seed a specific season:

```bash
python3 manage.py seed_data --season 2023-24
```

## Run

```bash
python3 manage.py runserver
```

## Endpoints

All stat endpoints accept an optional `?season=2024-25` query parameter. If omitted, the latest season is used.

### `GET /api/chart/bar/points/`

Returns average points per game for all 30 NBA teams.

### `GET /api/chart/bar/steals/`

Returns steals per game for all 30 NBA teams.

### `GET /api/chart/bar/rebounds/`

Returns rebounds per game for all 30 NBA teams.

### `GET /api/chart/bar/wins/`

Returns total wins for all 30 NBA teams. Wins are constrained to sum to 1230 (correct for a 30-team, 82-game season), with a minimum of 15 and maximum of 73 wins per team.

### `GET /api/teams/logos/`

Returns each NBA team with a base64-encoded SVG logo. Logos use team colors and varied shapes (circle, square, diamond, hexagon, triangle) for visual contrast.

### `GET /api/teams/rankings/`

Returns all 30 NBA teams ranked by a weighted composite score:
- 64% wins
- 12% points per game
- 12% steals per game
- 12% rebounds per game

## Models

- **Team** — name and conference (Eastern/Western)
- **SeasonStats** — per-team, per-season stats (wins, points, steals, rebounds per game). Unique on (team, season).

## CORS

Configured to allow requests from `http://localhost:5173`.
