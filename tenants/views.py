from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Tenant
from .forms import TenantForm

def tenant_list(request):
    tenants = Tenant.objects.all()
    return render(request, 'tenants/list.html', {'tenants': tenants})

@login_required
def tenant_create(request):
    if request.method == "POST":
        form = TenantForm(request.POST)
        if form.is_valid():
            tenant = form.save()
            messages.success(request, f"Tenant {tenant} was added.")
            return redirect("tenants:list")
    else:
        form = TenantForm()
    return render(request, "tenants/create.html", {"form": form})

