from django.shortcuts import render
from django.http import HttpResponse

def raqam_view(request):
    return HttpResponse("bu raqam ilovasi")

def another_raqam_view(request):
    return HttpResponse("bu yana bir raqam ilovasi")
# Create your views here.
