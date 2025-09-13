from django.contrib import admin
from .models import WorkOrder

@admin.register(WorkOrder)
class WorkOrderAdmin(admin.ModelAdmin):
    list_display = ('title', 'unit', 'status', 'priority', 'reported_on', 'resolved_on', 'cost')
    list_filter = ('status', 'priority')
    search_fields = ('title', 'description')
