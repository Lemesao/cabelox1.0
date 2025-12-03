from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home_trancas (request):
    return HttpResponse("trancas_home")
def trancas_box(request):
    return HttpResponse("trancas_box")
def trancas_nago(request):
    return HttpResponse("trancas_nago")
def trancas_soltas(request):
    return HttpResponse("trancas_soltas")