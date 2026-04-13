from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Author
from .forms import AuthorModelForm

class AuthorListView(ListView):
    model = Author
    template_name = 'authors/index.html'
    context_object_name = 'authors'

class AuthorShowView(DetailView):
    model = Author
    template_name = 'authors/show.html'
    context_object_name = 'author'

class AuthorCreateView(CreateView):
    model = Author
    form_class = AuthorModelForm
    template_name = 'authors/create.html'
    success_url = reverse_lazy('authors:index')

class AuthorEditView(UpdateView):
    model = Author
    form_class = AuthorModelForm
    template_name = 'authors/edit.html'
    success_url = reverse_lazy('authors:index')

class AuthorDeleteView(DeleteView):
    model = Author
    template_name = 'authors/delete.html'
    success_url = reverse_lazy('authors:index')