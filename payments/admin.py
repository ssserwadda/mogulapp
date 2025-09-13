from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('lease', 'date', 'amount', 'method', 'reference')
    list_filter = ('method', 'date')
    search_fields = ('reference', 'lease__tenant__first_name', 'lease__tenant__last_name')
