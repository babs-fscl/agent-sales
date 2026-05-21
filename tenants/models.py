from django.db import models
from django.contrib.auth.models import AbstractUser


class Tenant(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    # Paystack fields
    paystack_customer_code = models.CharField(max_length=100, blank=True, null=True)
    is_active_subscription = models.BooleanField(default=False)
    subscription_plan = models.CharField(max_length=50, choices=(
        ('free', 'Free'),
        ('monthly', 'Monthly'),
        ('custom', 'Custom'),
    ), default='free')
    query_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name


class User(AbstractUser):
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, null=True, blank=True, related_name='users')

    def __str__(self):
        return self.username
