from rest_framework import serializers
from .models import City


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'name', 'country', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class WeatherSerializer(serializers.Serializer):
    city_id = serializers.IntegerField()
    city_name = serializers.CharField()
    date = serializers.DateField()
    temperature_c = serializers.FloatField(required=False, allow_null=True)
    temperature_f = serializers.FloatField(required=False, allow_null=True)
    condition = serializers.CharField(required=False, allow_null=True)
    humidity = serializers.IntegerField(required=False, allow_null=True)
    wind_kph = serializers.FloatField(required=False, allow_null=True)
    description = serializers.CharField(required=False, allow_null=True)

