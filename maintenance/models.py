from django.db import models
from properties.models import Unit

class WorkOrder(models.Model):
    class Status(models.TextChoices):
        OPEN = 'open', 'Open'
        IN_PROGRESS = 'in_progress', 'In Progress'
        CLOSED = 'closed', 'Closed'

    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, related_name='workorders')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.OPEN)
    priority = models.PositiveSmallIntegerField(default=3, help_text='1=High, 5=Low')
    reported_on = models.DateField(auto_now_add=True)
    resolved_on = models.DateField(null=True, blank=True)
    cost = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return self.title
