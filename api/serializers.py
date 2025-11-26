from rest_framework import serializers

class WeatherResponseSerializer(serializers.Serializer):
    cached = serializers.BooleanField()
    source = serializers.CharField()
    queried_city = serializers.CharField()
    interesting = serializers.DictField()
    vendor_response = serializers.DictField()
