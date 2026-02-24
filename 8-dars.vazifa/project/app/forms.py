from django import forms
from .models import ServiceCategory, Mechanic, Service

class ServiceCategoryForm(forms.ModelForm):
    class Meta:
        model = ServiceCategory
        fields = ['title']

class MechanicForm(forms.ModelForm):
    class Meta:
        model = Mechanic
        fields = ['full_name', 'experience_year', 'phone', 'is_active']

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['title', 'description', 'price', 'duration', 'is_available', 'category', 'mechanic']