from django import forms
from .models import Injury

class InjuryForm(forms.ModelForm):

    class Meta:
        model = Injury

        fields = [
            'artist',
            'injury_name',
            'severity',
            'status',
            'description',
            'recovery_notes',
            'proof_document',
            'date_reported',
        ]

        widgets = {
            'date_reported': forms.DateInput(attrs={'type': 'date'}),
        }
