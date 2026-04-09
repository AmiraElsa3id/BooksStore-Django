from django import forms
from .models import Book

class BookForm(forms.Form):
    title = forms.CharField(max_length=200)
    brief = forms.CharField(widget=forms.Textarea)
    image = forms.ImageField(required=False)
    no_of_pages = forms.IntegerField(min_value=1)
    price = forms.DecimalField(max_digits=10, decimal_places=2, min_value=0.01)

    # def clean_title(self):
    #     title = self.cleaned_data.get('title')
    #     if Book.objects.filter(title=title).exists():
    #         raise forms.ValidationError('A book with this title already exists!')
    #     return title

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price <= 0:
            raise forms.ValidationError('Price must be greater than 0!')
        return price

    def clean_no_of_pages(self):
        pages = self.cleaned_data.get('no_of_pages')
        if pages <= 0:
            raise forms.ValidationError('Number of pages must be greater than 0!')
        return pages

    def __init__(self, *args, **kwargs):
        self.book_id = kwargs.pop('book_id', None)
        super().__init__(*args, **kwargs)

    def clean_title(self):
        title = self.cleaned_data.get('title')
        qs = Book.objects.filter(title=title)
        if self.book_id:
            qs = qs.exclude(pk=self.book_id)
        if qs.exists():
            raise forms.ValidationError('A book with this title already exists!')
        return title