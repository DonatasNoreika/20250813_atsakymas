from django.contrib.auth.models import User
from django.db import models

class Profile(models.Model):
    user = models.OneToOneField(to=User, on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to="profile_pictures")

    def __str__(self):
        return self.user.username

