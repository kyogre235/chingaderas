from django.urls import path
from . import views
# Nombre de la aplicación
app_name = 'miTienditaDeLabubus'
urlpatterns = [
# Página principal de la tiendita
path('', views.index, name='index'),
]
