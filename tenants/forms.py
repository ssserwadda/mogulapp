from django import forms
from .models import Tenant

class TenantForm(forms.ModelForm):
    class Meta:
        model = Tenant
        fields = ["first_name", "last_name", "email", "phone"]
        widgets = {
            "first_name": forms.TextInput(attrs={"placeholder": "John"}),
            "last_name": forms.TextInput(attrs={"placeholder": "Doe"}),
            "email": forms.EmailInput(attrs={"placeholder": "name@example.com"}),
            "phone": forms.TextInput(attrs={"placeholder": "+256 7xx xxx xxx"}),
        }

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if email and Tenant.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("A tenant with this email already exists.")
        return email
