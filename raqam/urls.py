from django.urls import path
from .views import raqam_view, another_raqam_view
urlpatterns = [
    path('raqam_view', raqam_view, ),
    path('another_raqam_view', another_raqam_view,),
]