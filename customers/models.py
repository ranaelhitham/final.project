from django.db import models

# Create your models here.
from django.db import models

from django.db import models
from orders.models import Order

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name
