import datetime
import random
import requests
from django.shortcuts import render
from django.contrib import messages
from decouple import config

# Create your views here.
def home(request):
    weather_url = "https://api.openweathermap.org/data/2.5/weather"
    unsplash_url = "https://api.unsplash.com/search/photos"

    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'kolkata'

    weather_params = {
        'units': 'metric',
        'q': city,
        'appid': config('OPEN_WEATHER_API_KEY')
    }

    unsplash_params = {
        'page': 1,
        'per_page': 20,
        'orientation': 'landscape',
        'query': city
    }

    unsplash_headers = {
        'Authorization': f"Client-ID {config('UNSPLASH_ACCESS_KEY')}",
        'Accept-Version': 'v1'
    }

    get_city_weather = lambda: requests.get(weather_url, params=weather_params).json()
    get_city_image = lambda: requests.get(unsplash_url, params=unsplash_params, headers=unsplash_headers).json()

    try:
        data = get_city_weather()

        if int(data['cod']) != 200:
            raise Exception(data['message'])
        
        unsplash_res = get_city_image()
        
        context = {
            'description': data['weather'][0]['main'],
            'icon': data['weather'][0]['icon'],
            'temp': round(data['main']['temp']),
            'temp_min': round(data['main']['temp_min']),
            'temp_max': round(data['main']['temp_max']),
            'feels_like': round(data['main']['feels_like']),
            'calculation_time': data['dt'],
            'timezone': data['timezone'], 
            'day': datetime.date.today(),
            'city': city,
            'bg_url': unsplash_res['results'][random.randint(0, 19)]['urls']['full'],
            'error': ''
        }
        
        return render(request, 'index.html', context)
    except Exception as e:
        print('Error', e)
        context = {
            'error': 'Incorrect city name'
        }

        return render(request, 'index.html', context)