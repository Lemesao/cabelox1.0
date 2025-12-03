from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_trancas ,name='home_trança'),
    path('boxes', views.trancas_box ,name='trancas_box'),
    path('nagos', views.trancas_nago ,name='trancas_nago'),
    path('soltas', views.trancas_soltas ,name='trancas_soltas'),
]
