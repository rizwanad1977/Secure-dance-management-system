from django import forms
from .models import PerformanceRecord
from users.models import CustomUser

class PerformanceForm(forms.ModelForm):
    class Meta:
        model = PerformanceRecord
        fields = ["artist", "date", "performance_score", "duration_minutes", "notes"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["artist"].queryset = CustomUser.objects.filter(role="artist")

    def clean_performance_score(self):
        score = self.cleaned_data.get("performance_score")
        if score is not None and (score < 0 or score > 100):
            raise forms.ValidationError("Score must be between 0 and 100.")
        return score
