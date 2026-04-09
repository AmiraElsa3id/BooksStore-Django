from django.contrib import admin

# Register your models here.

from .models import Book

class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'no_of_pages', 'created_at')
    search_fields = ('title',)

admin.site.register(Book, BookAdmin)