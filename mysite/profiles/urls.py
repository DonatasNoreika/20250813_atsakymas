
from django.urls import path
from .views import profile_update

urlpatterns = [
    path("", profile_update, name="profile"),
]
