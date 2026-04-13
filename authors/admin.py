

from django.contrib import admin

# Register your models here.

from .models import Author

class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'gender', 'created_at','display_books')
    search_fields = ('name', 'email')

    def display_books(self, obj):
        return ", ".join(book.title for book in obj.books.all())

    display_books.short_description = 'Books'

admin.site.register(Author, AuthorAdmin)