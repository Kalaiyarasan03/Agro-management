
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Roles(models.TextChoices):
        FARMER = 'FARMER', 'Farmer'
        BUYER_HEAD = 'BUYER_HEAD', 'Buyer Head'
        BUYER = 'BUYER', 'Buyer'
        MANAGER = 'MANAGER', 'Manager'
        ADMIN = 'ADMIN', 'Admin'

    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.FARMER)
    region = models.CharField(max_length=100, blank=True, help_text="Region/location for farmers")
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def is_farmer(self): return self.role == self.Roles.FARMER
    def is_buyer_head(self): return self.role == self.Roles.BUYER_HEAD
    def is_buyer(self): return self.role == self.Roles.BUYER
    def is_manager(self): return self.role == self.Roles.MANAGER
    def is_admin(self): return self.role == self.Roles.ADMIN


