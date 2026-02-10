# Team Stats Backend

A Django REST Framework backend that serves fake NBA team statistics data.

## Setup

```bash
pip install django djangorestframework django-cors-headers
```

## Run

```bash
python3 manage.py runserver
```

## Endpoints

### `GET /api/chart/bar/points/`

Returns average points per game (98.0–122.0) for all 30 NBA teams.

### `GET /api/chart/bar/steals/`

Returns steals per game (5.0–10.0) for all 30 NBA teams.

### `GET /api/chart/bar/rebounds/`

Returns rebounds per game (38.0–52.0) for all 30 NBA teams.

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

## CORS

Configured to allow requests from `http://localhost:5173`.
