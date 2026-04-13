# from django import forms
# from .models import Book
# from authors.models import Author

# class BookForm(forms.Form):
#     title = forms.CharField(max_length=200)
#     brief = forms.CharField(widget=forms.Textarea)
#     image = forms.ImageField(required=False)
#     no_of_pages = forms.IntegerField(min_value=1)
#     price = forms.DecimalField(max_digits=10, decimal_places=2, min_value=0.01)
#     authors = forms.ModelMultipleChoiceField(queryset=Author.objects.all(), required=False)

#     # def clean_title(self):
#     #     title = self.cleaned_data.get('title')
#     #     if Book.objects.filter(title=title).exists():
#     #         raise forms.ValidationError('A book with this title already exists!')
#     #     return title

#     def clean_price(self):
#         price = self.cleaned_data.get('price')
#         if price <= 0:
#             raise forms.ValidationError('Price must be greater than 0!')
#         return price

#     def clean_no_of_pages(self):
#         pages = self.cleaned_data.get('no_of_pages')
#         if pages <= 0:
#             raise forms.ValidationError('Number of pages must be greater than 0!')
#         return pages

#     def __init__(self, *args, **kwargs):
#         self.book_id = kwargs.pop('book_id', None)
#         super().__init__(*args, **kwargs)

#     def clean_title(self):
#         title = self.cleaned_data.get('title')
#         qs = Book.objects.filter(title=title)
#         if self.book_id:
#             qs = qs.exclude(pk=self.book_id)
#         if qs.exists():
#             raise forms.ValidationError('A book with this title already exists!')
#         return title




from django import forms
from .models import Book
from authors.models import Author


class BookForm(forms.Form):
    title = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    brief = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4})
    )
    image = forms.ImageField(
        required=False,
        widget=forms.FileInput(attrs={'class': 'form-control'})
    )
    no_of_pages = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    price = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=0.01,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'})
    )
    authors = forms.ModelMultipleChoiceField(
        queryset=Author.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'}),
        label="Authors"
    )

    def __init__(self, *args, **kwargs):
        self.book_id = kwargs.pop('book_id', None)
        super().__init__(*args, **kwargs)

        # Optional: Make authors checkboxes look nicer and ordered
        self.fields['authors'].queryset = Author.objects.order_by('name')  # assuming Author has a 'name' field

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if not title:
            return title

        qs = Book.objects.filter(title=title)
        if self.book_id:
            qs = qs.exclude(pk=self.book_id)
        if qs.exists():
            raise forms.ValidationError('A book with this title already exists!')
        return title

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price <= 0:
            raise forms.ValidationError('Price must be greater than 0!')
        return price

    def clean_no_of_pages(self):
        pages = self.cleaned_data.get('no_of_pages')
        if pages is not None and pages <= 0:
            raise forms.ValidationError('Number of pages must be greater than 0!')
        return pages