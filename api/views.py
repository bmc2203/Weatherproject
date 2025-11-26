from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .vendor import fetch_current_weather
from .serializers import WeatherResponseSerializer

class WeatherAPIView(APIView):
    def get(self, request):
        city = request.query_params.get('city','').strip()
        if not city:
            return Response({'detail':'city query parameter is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            vendor_data, source = fetch_current_weather(city)
        except Exception as e:
            return Response({'detail':'error fetching vendor data','error': str(e)}, status=status.HTTP_502_BAD_GATEWAY)

        if isinstance(vendor_data, dict) and vendor_data.get('cod') and int(vendor_data.get('cod')) != 200:
            return Response({'detail':'vendor returned error','vendor': vendor_data}, status=status.HTTP_502_BAD_GATEWAY)

        main = vendor_data.get('main',{})
        wind = vendor_data.get('wind',{})
        sys = vendor_data.get('sys',{})
        weather_list = vendor_data.get('weather',[])
        weather = weather_list[0] if weather_list else {}

        interesting = {
            'temperature_c': main.get('temp'),
            'feels_like_c': main.get('feels_like'),
            'pressure_hpa': main.get('pressure'),
            'humidity_pct': main.get('humidity'),
            'wind_speed_m_s': wind.get('speed'),
            'wind_deg': wind.get('deg'),
            'weather_main': weather.get('main'),
            'weather_description': weather.get('description'),
            'sunrise_utc': sys.get('sunrise'),
            'sunset_utc': sys.get('sunset'),
        }

        payload = {
            'cached': source == 'cache',
            'source': source,
            'queried_city': city,
            'interesting': interesting,
            'vendor_response': vendor_data,
        }

        serializer = WeatherResponseSerializer(payload)
        return Response(serializer.data)
