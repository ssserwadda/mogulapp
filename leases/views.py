from django.shortcuts import render
from .models import Lease
def lease_list(request):
    leases = Lease.objects.select_related('tenant', 'unit')
    return render(request, 'leases/list.html', {'leases': leases})
