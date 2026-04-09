from django.contrib import admin
from django.urls import path ,re_path
from django.views.static import serve
from django.shortcuts import render


from django.conf import settings
from django.conf.urls.static import static

from books import views as books_views
from authors import views as authors_views
from contact import views as contact_views
from about import views as about_views

def custom_404(request, exception):
    return render(request, '404.html', status=404)

handler404 = custom_404

urlpatterns = [
    path('admin/', admin.site.urls),

    # Books
    path('', books_views.index, name='index'),
    path('books/show/<int:pk>', books_views.show, name='show'),
    path('books/create/', books_views.create, name='create'),
    path('books/edit/<int:pk>', books_views.edit, name='edit'),
    path('books/delete/<int:pk>', books_views.delete, name='delete'),

    # Other Apps
    path('about/', about_views.index, name='about.index'),
    path('contact/', contact_views.index, name='contact.index'),
    path('authors/', authors_views.index, name='authors.index'),]

# ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += [
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]




