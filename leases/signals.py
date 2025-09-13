from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Lease
from properties.models import Unit

@receiver(post_save, sender=Lease)
def update_unit_occupancy(sender, instance: Lease, **kwargs):
    unit = instance.unit
    # Mark unit occupied if there exists any ACTIVE lease for it.
    from django.db.models import Q
    occupied = Lease.objects.filter(unit=unit, status=Lease.Status.ACTIVE).exists()
    if unit.is_occupied != occupied:
        unit.is_occupied = occupied
        unit.save(update_fields=['is_occupied'])
