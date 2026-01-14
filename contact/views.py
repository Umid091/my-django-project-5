from django.shortcuts import render
from django.http import HttpResponse

def contact_view(request):
    return HttpResponse("Umid.")

def another_contact_view(request):
    return HttpResponse("umidjon")
