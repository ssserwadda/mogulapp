from django.contrib import admin
from .models import Lease

@admin.register(Lease)
class LeaseAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'unit', 'start_date', 'end_date', 'rent', 'status')
    list_filter = ('status', 'start_date')
    search_fields = ('tenant__first_name', 'tenant__last_name', 'unit__unit_number')
