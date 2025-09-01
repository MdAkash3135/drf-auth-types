from django.urls import path
from .views import HelloBasicAuthView

urlpatterns = [
    path('hello/', HelloBasicAuthView.as_view(), name='hello-basic-auth'),
]