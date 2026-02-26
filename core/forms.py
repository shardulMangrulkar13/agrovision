from django import forms
from django.contrib.auth.models import User  # pylint: disable=import-error
from django.contrib.auth.forms import UserCreationForm
import numpy as np

class UserRegisterForm(UserCreationForm):
    """User registration form"""
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=100, required=False)
    last_name = forms.CharField(max_length=100, required=False)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].help_text = 'Password must contain at least 8 characters'
        self.fields['password2'].help_text = 'Enter the same password for verification'


class PredictionForm(forms.Form):
    """Form for crop yield prediction"""
    CROP_CHOICES = [
        ('', 'Select Crop Type'),
        ('Wheat', 'Wheat'),
        ('Rice', 'Rice'),
        ('Maize', 'Maize'),
    ]
    
    rainfall = forms.FloatField(
        label='Annual Rainfall (mm)',
        min_value=0,
        widget=forms.NumberInput(attrs={
            'placeholder': 'e.g., 800',
            'class': 'form-control',
            'step': '0.01'
        })
    )
    
    area = forms.FloatField(
        label='Farm Area (hectares)',
        min_value=0.1,
        widget=forms.NumberInput(attrs={
            'placeholder': 'e.g., 5',
            'class': 'form-control',
            'step': '0.01'
        })
    )
    
    soil_n = forms.FloatField(
        label='Soil Nitrogen (kg/ha)',
        min_value=0,
        widget=forms.NumberInput(attrs={
            'placeholder': 'e.g., 50',
            'class': 'form-control',
            'step': '0.01'
        })
    )
    
    soil_p = forms.FloatField(
        label='Soil Phosphorus (kg/ha)',
        min_value=0,
        widget=forms.NumberInput(attrs={
            'placeholder': 'e.g., 25',
            'class': 'form-control',
            'step': '0.01'
        })
    )
    
    soil_k = forms.FloatField(
        label='Soil Potassium (kg/ha)',
        min_value=0,
        widget=forms.NumberInput(attrs={
            'placeholder': 'e.g., 40',
            'class': 'form-control',
            'step': '0.01'
        })
    )
    
    soil_ph = forms.FloatField(
        label='Soil pH',
        min_value=4.0,
        max_value=9.0,
        widget=forms.NumberInput(attrs={
            'placeholder': 'e.g., 6.5',
            'class': 'form-control',
            'step': '0.1'
        })
    )
    
    crop_type = forms.ChoiceField(
        label='Crop Type',
        choices=CROP_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    market_price = forms.FloatField(
        label='Market Price (₹/tonne)',
        min_value=100,
        widget=forms.NumberInput(attrs={
            'placeholder': 'e.g., 2000',
            'class': 'form-control',
            'step': '0.01'
        })
    )
    
    total_cost = forms.FloatField(
        label='Total Cost (₹)',
        min_value=0,
        widget=forms.NumberInput(attrs={
            'placeholder': 'e.g., 50000',
            'class': 'form-control',
            'step': '0.01'
        })
    )
    
    def clean(self):
        cleaned_data = super().clean()
        rainfall = cleaned_data.get('rainfall')
        area = cleaned_data.get('area')
        soil_n = cleaned_data.get('soil_n')
        soil_p = cleaned_data.get('soil_p')
        soil_k = cleaned_data.get('soil_k')
        soil_ph = cleaned_data.get('soil_ph')
        crop_type = cleaned_data.get('crop_type')
        
        if rainfall is not None and rainfall < 0:
            raise forms.ValidationError("Rainfall must be a non-negative number")
        if area is not None and area < 0.1:
            raise forms.ValidationError("Farm area must be at least 0.1 hectares")
        if soil_n is not None and soil_n < 0:
            raise forms.ValidationError("Soil nitrogen must be a non-negative number")
        if soil_p is not None and soil_p < 0:
            raise forms.ValidationError("Soil phosphorus must be a non-negative number")
        if soil_k is not None and soil_k < 0:
            raise forms.ValidationError("Soil potassium must be a non-negative number")
        if soil_ph is not None and soil_ph < 4.0 or soil_ph > 9.0:
            raise forms.ValidationError("Soil pH must be between 4.0 and 9.0")
        if crop_type is not None and crop_type == '':
            raise forms.ValidationError("Crop type must be selected")
        
        return cleaned_data
