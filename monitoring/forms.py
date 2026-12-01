from django import forms

from .models import WaterQuality, WaterImage


class WaterQualityForm(forms.ModelForm):

    class Meta:

        model = WaterQuality

        fields = [
            'ph',
            'turbidity',
            'tds',
            'temperature',
            'dissolved_oxygen'
        ]

        widgets = {

            'ph': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'placeholder': 'Enter pH'
                }
            ),

            'turbidity': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'placeholder': 'Enter turbidity (NTU)'
                }
            ),

            'tds': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'placeholder': 'Enter TDS (mg/L)'
                }
            ),

            'temperature': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'placeholder': 'Enter temperature (°C)'
                }
            ),

            'dissolved_oxygen': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'placeholder': 'Enter dissolved oxygen (mg/L)'
                }
            )
        }


class WaterImageForm(forms.ModelForm):

    class Meta:

        model = WaterImage

        fields = ['image']

        widgets = {

            'image': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control',
                    'accept': 'image/*'
                }
            )
        }
        