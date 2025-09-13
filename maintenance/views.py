from django.shortcuts import render
from .models import WorkOrder
def workorder_list(request):
    wos = WorkOrder.objects.select_related('unit')
    return render(request, 'maintenance/list.html', {'workorders': wos})
