# Graph Data API

A Django REST Framework backend that serves fake line chart data.

## Setup

```bash
pip install django djangorestframework django-cors-headers
```

## Run

```bash
python3 manage.py runserver
```

## Endpoint

### `GET /api/chart/line/`

Returns randomized line chart data with monthly labels and two datasets.

**Example response:**

```json
{
  "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
  "datasets": [
    {"label": "Revenue", "data": [3421, 7102, 5834, 2190, 8456, 4312, 6789, 1923, 7541, 3267, 9012, 4578]},
    {"label": "Expenses", "data": [1523, 4890, 3201, 6742, 2345, 5678, 1234, 4567, 6890, 3456, 2109, 5432]}
  ]
}
```

## CORS

Configured to allow requests from `http://localhost:5173`.
