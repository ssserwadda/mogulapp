from django.urls import path
from . import views
app_name = 'tenants'

urlpatterns = [
    path('', views.tenant_list, name='list'),
    path('new/', views.tenant_create, name='create'),  # <-- add
]
