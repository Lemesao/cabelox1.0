from . import views
from agendamento import urls
from calendario import urls
from trancas import urls
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.vizualizarHome ,name='vizualizarHome'),
    path('agendamento/', urls.agendamento ,name='agendar_atendimento'),
    path('calendario/', urls.calendario ,name='ver_calendario'),
    path('trancas/', urls.trancas ,name='ver_trancas'),
]
