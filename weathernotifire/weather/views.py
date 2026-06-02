import requests
from django.shortcuts import render

def current_weather(request):
    city = request.GET.get('city')

    weather_data = None

    if city:
        api_key = "9678e05851206e0a6c78c6416e56fac0"
        url = "http://api.openweathermap.org/data/2.5/weather"
        params = {
            'q': city,
            'appid': api_key,
            'units': 'metric'
        }

        try:
            response = requests.get(url, params=params)
            data = response.json()

            if response.status_code == 200:
                weather_data = {
                    'city': data.get('name', city),
                    'temperature': round(data['main']['temp'], 1),
                    'condition': data['weather'][0]['description'],
                    'humidity': data['main']['humidity'],
                    'wind_speed': data['wind']['speed'],
                    'feels_like': round(data['main']['feels_like'], 1)
                }
            else:
                weather_data = None
        except Exception as e:
            print(f"Error fetching weather: {e}")
            weather_data = None

    return render(request, 'weather.html', {'weather_data': weather_data, 'city': city})