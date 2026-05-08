from django import forms 

from .models import Field , Job , Comment
from django.core.validators import ValidationError

class JobForm(forms.ModelForm):
    class Meta: 
        model = Job
        fields = "__all__" 
        widgets = {
            'name' : forms.TextInput(attrs={
                "class" : "form-control"
            }) , 
            'description' : forms.Textarea(attrs={
                'class' : "form-control"
            }) ,
            'salary' : forms.NumberInput(attrs={
                'class' : "form-control"
            }) ,
            'address' : forms.TextInput(attrs={
                'class' : 'form-control'
            }) , 
            'field' : forms.Select(attrs={
                'class' : 'form-select'
            }) , 
            'image' : forms.FileInput(attrs={
                'class' : 'form-control'
            })
        }

    def clean(self):
        cleaned_data = super().clean()

        salary = cleaned_data.get('salary')
        if salary <= 0:
            raise ValidationError('Maosh 0 dan kichkina bolishi mumkin emas')

        name = cleaned_data.get('name')
        if not name.istitle() : 
            raise ValidationError('Ish nomi katta harf bilan boshlanishi kerak')

        return cleaned_data

class FieldForm(forms.ModelForm):
    class Meta:
        model = Field
        fields = "__all__"
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'})
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',) 
