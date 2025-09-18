from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse("Bienvenido a la API. Visita /api/ para acceder a los endpoints.")

urlpatterns = [
    path('', home, name='home'),
    path('api/', include('productos.urls')),
]