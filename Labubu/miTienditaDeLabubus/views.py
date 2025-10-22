from django.http import HttpResponse
from django.shortcuts import render
from .models import Labubu
# Create your views here.
def index(request):
    labubuRosa = Labubu.objects.get(nombre='Original', color='Rosa pastel')
    return render(request, 'index.html', {'labubuRosa': 'labubuRosa'})
#    return render(request, "index.html")

