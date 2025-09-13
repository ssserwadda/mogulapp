from django.shortcuts import render
from .models import Property, Unit
def property_list(request):
    props = Property.objects.all().prefetch_related('units')
    return render(request, 'properties/list.html', {'properties': props})
