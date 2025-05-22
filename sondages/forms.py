from django import forms
from .models import Question, Choix
from django.utils import timezone

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['question_text', 'pub_date']
        widgets = {
            'pub_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:  # Si le formulaire est utilisé pour créer une nouvelle question
            self.fields['pub_date'].initial = timezone.now().date()

class ChoixForm(forms.ModelForm):
    class Meta:
        model = Choix
        fields = ['choix_text']