from django.shortcuts import render, redirect
from properties.models import Property, Unit
from tenants.models import Tenant
from leases.models import Lease
from payments.models import Payment
from maintenance.models import WorkOrder


from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def index(request):
    context = {
        "property_count": Property.objects.count(),
        "unit_count": Unit.objects.count(),
        "tenant_count": Tenant.objects.count(),
        "active_leases": Lease.objects.filter(status=Lease.Status.ACTIVE).count(),
        "payments_month": Payment.objects.filter().count(),
        "open_workorders": WorkOrder.objects.filter(status=WorkOrder.Status.OPEN).count(),
    }
    return render(request, "dashboard/index.html", context)



def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard:index")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})
