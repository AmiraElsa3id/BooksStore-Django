from django.db import models
from django.urls import reverse



class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    bio = models.TextField()
    gender = models.CharField(choices=[('m', 'Male'), ('f', 'Female')], max_length=1, default='m')
    image = models.ImageField(upload_to='authors/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    @property
    def show_url(self):
        return  reverse("authors.show", args=[self.id])

    @property
    def image_url(self):
        if self.image:
            return f'{self.image.url}'

        else:
            return f'/media/authors/images/default.png'