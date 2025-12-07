from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from datetime import datetime
from .models import City
from .serializers import CitySerializer, WeatherSerializer
from .services import WeatherService


class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer
    
    @action(detail=True, methods=['get'], url_path='weather')
    def weather(self, request, pk=None):
        city = self.get_object()
        date = request.query_params.get('date', None)
        
        if date:
            try:
                datetime.strptime(date, '%Y-%m-%d')
            except ValueError:
                raise ValidationError({
                    'date': 'Invalid date format. Expected YYYY-MM-DD format.'
                })
        
        weather_service = WeatherService()
        try:
            weather_data = weather_service.get_weather(city.name, date)
            weather_data['city_id'] = city.id
            
            serializer = WeatherSerializer(weather_data)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {'error': f'Failed to fetch weather data: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

