from django.db import models
from tenants.models import Tenant
from properties.models import Unit

class Lease(models.Model):
    class Status(models.TextChoices):
        ACTIVE = 'active', 'Active'
        TERMINATED = 'terminated', 'Terminated'
        PENDING = 'pending', 'Pending'

    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name='leases')
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, related_name='leases')
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    rent = models.DecimalField(max_digits=12, decimal_places=2)
    deposit = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Lease: {self.tenant} - {self.unit}"
