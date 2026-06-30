from django import forms
from .models import Activity

class ActivityForm(forms.ModelForm):
    class Meta:
        model = Activity
        fields = ["title", "description", "location", "event_date", "status"]
        widgets = {"event_date": forms.DateInput(attrs={"type": "date"})}
