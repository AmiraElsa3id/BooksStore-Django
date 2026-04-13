

from django import forms
import datetime
from authors.models import Author





# automatically create form based on model structure


class AuthorModelForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = '__all__'

    def clean_name(self):
        name = self.cleaned_data['name']

        if len(name.strip()) < 3:
            raise forms.ValidationError(
                "Name must be at least 3 characters."
            )

        return name

    def clean_email(self):
        email = self.cleaned_data['email']

        qs = Author.objects.filter(email=email)

        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise forms.ValidationError("Email already exists.")

        return email

    def clean_bio(self):
        bio = self.cleaned_data['bio']

        if len(bio.strip()) < 10:
            raise forms.ValidationError(
                "Bio must be at least 10 characters."
            )

        return bio

    def clean_gender(self):
        gender = self.cleaned_data['gender']

        if gender not in ['m', 'f']:
            raise forms.ValidationError(
                "Gender must be either 'm' or 'f'."
            )

        return gender