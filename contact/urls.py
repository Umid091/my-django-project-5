from django.urls import path
from .views import contact_view, another_contact_view

urlpatterns = [
    path('contact_view', contact_view, ),
    path('another_contact_view', another_contact_view,),
]