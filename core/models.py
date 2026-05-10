from django.db import models
from django.contrib.auth.models import AbstractUser

class Tenant(models.Model):
    name = models.CharField(max_length=100)
    domain = models.CharField(max_length=100, unique=True)  # Domain for tenant-specific access
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    stripe_customer_id = models.CharField(max_length=255, null=True, blank=True)  # Stripe customer ID

    def __str__(self):
        return self.name


class User(AbstractUser):
    TENANT_ROLES = (
        ('admin', 'Admin'),
        ('manager', 'Manager'),
        ('user', 'User'),
    )

    tenant = models.ForeignKey('core.Tenant', on_delete=models.CASCADE, null=True, blank=True)
    role = models.CharField(max_length=20, choices=TENANT_ROLES, default='user')

    def is_admin(self):
        return self.role == 'admin'

    def is_manager(self):
        return self.role == 'manager'

    def __str__(self):
        return f"{self.username} ({self.tenant.name if self.tenant else 'No Tenant'})"

class Project(models.Model):
    name = models.CharField(max_length=100)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Plan(models.Model):
    BILLING_INTERVALS = (
        ('month', 'Monthly'),
        ('year', 'Yearly'),
    )
    
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    stripe_price_id = models.CharField(max_length=255, unique=True)  # Stripe Price ID
    stripe_product_id = models.CharField(max_length=255, null=True, blank=True)  # Stripe Product ID
    price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=10, default='usd')
    billing_interval = models.CharField(max_length=10, choices=BILLING_INTERVALS, default='month')
    features = models.TextField(default='', blank=True)  # JSON or text of features
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - ${self.price}/{self.billing_interval}"


class Subscription(models.Model):
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('canceled', 'Canceled'),
        ('past_due', 'Past Due'),
        ('incomplete', 'Incomplete'),
    )
    
    tenant = models.OneToOneField(Tenant, on_delete=models.CASCADE, related_name='subscription')
    plan = models.ForeignKey(Plan, on_delete=models.SET_NULL, null=True)
    stripe_subscription_id = models.CharField(max_length=255, unique=True)  # Stripe Subscription ID
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='incomplete')
    current_period_start = models.DateTimeField(null=True, blank=True)
    current_period_end = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.tenant.name} - {self.plan.name if self.plan else 'No Plan'}"
