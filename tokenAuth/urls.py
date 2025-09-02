from django.urls import path
from .views import HelloTokenAuthView

urlpatterns = [
    path('hello-token-auth/', HelloTokenAuthView.as_view(), name='hello-token-auth'),
]