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
