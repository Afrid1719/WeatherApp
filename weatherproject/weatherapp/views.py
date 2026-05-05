import datetime
import requests
from django.shortcuts import render
from django.contrib import messages
from decouple import config

# Create your views here.
def home(request):

    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'kolkata'

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={config('OPEN_WEATHER_API_KEY')}"
    PARAMS = {'units': 'metric'}

    unsplash_headers = {
        'Authorization': f"Client-ID {config('UNSPLASH_ACCESS_KEY')}",
        'Accept-Version': 'v1'
    }

    get_city_image = lambda c: requests.get(f"https://api.unsplash.com/search/photos?page=1&per_page=1&orientation=landscape&query={c}", headers=unsplash_headers).json()

    try:
        data = requests.get(url,PARAMS).json()
        unsplash_res = get_city_image(city)['results'][0]
        
        context = {
            'description': data['weather'][0]['description'],
            'icon': data['weather'][0]['icon'],
            'temp': data['main']['temp'],
            'day': datetime.date.today(),
            'city': city,
            'bg_url': unsplash_res['urls']['full'],
            'exception_occurred': False
        }
    
        return render(request, 'index.html', context)
    except Exception as e:
        print(e)
        messages.error(request, 'Entered city is not available in the API')
        day = datetime.date.today()

        context = {
            'description': 'Clear Sky',
            'icon': '01d',
            'temp': '28',
            'day': day,
            'city': 'Kolkata',
            'exception_occurred': True
        }

        return render(request, 'index.html', context)