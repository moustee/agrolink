from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [('farmer', 'Farmer'), ('buyer', 'Buyer')]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='buyer')
    phone = models.CharField(max_length=20, blank=True)
    state = models.CharField(max_length=100, blank=True)

    def is_farmer(self):
        return self.role == 'farmer'

    def is_buyer(self):
        return self.role == 'buyer'

    def __str__(self):
        return f"{self.get_full_name()} ({self.role})"
