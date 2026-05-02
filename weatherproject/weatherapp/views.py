import datetime
import requests
from django.shortcuts import render

# Create your views here.
def home(request):

    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'kolkata'

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=a7e1d01582590517bf47793ce5cbfa0c"
    PARAMS = {'units': 'metric'}

    data = requests.get(url,PARAMS).json()
    
    context = {
        'description': data['weather'][0]['description'],
        'icon': data['weather'][0]['icon'],
        'temp': data['main']['temp'],
        'day': datetime.date.today(),
        'city': city
    }

    return render(request, 'index.html', context)