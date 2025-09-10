
from django import forms
from .models import ProductSubmission
from products.models import Category, SubCategory

class SubmissionForm(forms.ModelForm):
    class Meta:
        model = ProductSubmission
        fields = ['category','subcategory','price_per_unit','quantity_available','location']
        widgets = {
            'category': forms.Select(attrs={'class':'border rounded p-2 w-full'}),
            'subcategory': forms.Select(attrs={'class':'border rounded p-2 w-full'}),
            'price_per_unit': forms.NumberInput(attrs={'class':'border rounded p-2 w-full', 'step':'0.01'}),
            'quantity_available': forms.NumberInput(attrs={'class':'border rounded p-2 w-full', 'step':'0.01'}),
            'location': forms.TextInput(attrs={'class':'border rounded p-2 w-full'}),
        }
