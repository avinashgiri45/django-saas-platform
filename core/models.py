from django.db import models

from django.db import models

class Tenant(models.Model):
    name = models.CharField(max_length=100)
    domain = models.CharField(max_length=100, unique=True)  # Domain for tenant-specific access
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
