from django.urls import path
from . import views
app_name = 'authors'
urlpatterns = [
    path('', views.AuthorListView.as_view(), name='index'),
    path('create/', views.AuthorCreateView.as_view(), name='create'),
    path('<int:pk>/', views.AuthorShowView.as_view(), name='show'),
    path('edit/<int:pk>', views.AuthorEditView.as_view(), name='edit'),
    path('delete/<int:pk>', views.AuthorDeleteView.as_view(), name='delete'),
]