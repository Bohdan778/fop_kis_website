from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': "Ваше ім'я"}),
            'email': forms.EmailInput(attrs={'placeholder': 'Ваш Email'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Ваш телефон'}),
            'message': forms.Textarea(attrs={'placeholder': 'Ваше повідомлення', 'rows': 4}),
        }