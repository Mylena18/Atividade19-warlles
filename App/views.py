from django.shortcuts import render
from django.http import HttpResponse

def site(request, dominio):
    return HttpResponse(f"Domínio recebido: {dominio}")
# Create your views here.
