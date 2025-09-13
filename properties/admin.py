from django.contrib import admin
from .models import Property, Unit

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'country', 'created_at')
    search_fields = ('name', 'city', 'country')

@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ('property', 'unit_number', 'bedrooms', 'bathrooms', 'rent_amount', 'is_occupied')
    list_filter = ('property', 'is_occupied')
    search_fields = ('unit_number',)
