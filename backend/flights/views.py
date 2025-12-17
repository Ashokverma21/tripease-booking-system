from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from .models import Flight
from .serializers import FlightSerializer
from datetime import datetime

class FlightSearchView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        source = request.GET.get("source")
        destination = request.GET.get("destination")
        date = request.GET.get("date")

        flights = Flight.objects.all()

        if source:
            flights = flights.filter(source__iexact=source)

        if destination:
            flights = flights.filter(destination__iexact=destination)

        if date:
            try:
                parsed_date = datetime.strptime(date, "%Y-%m-%d").date()
                flights = flights.filter(departure_date=parsed_date)
            except ValueError:
                return Response(
                    {"error": "Invalid date format. Use YYYY-MM-DD"},
                    status=400
                )

        serializer = FlightSerializer(flights, many=True)
        return Response(serializer.data)
