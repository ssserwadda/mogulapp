from django.shortcuts import render
from .models import Payment
def payment_list(request):
    payments = Payment.objects.select_related('lease', 'lease__tenant')
    return render(request, 'payments/list.html', {'payments': payments})
