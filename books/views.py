# from django.shortcuts import render
#
# # Create your views here.
# #  book_info -> id,title, breif, image, no_of_page , price
# books = [
#     {
#         "id": 1,
#         "title": "The Great Gatsby",
#         "author": "F. Scott Fitzgerald",
#         "image": "pic1.jpeg",
#         "no_of_pages": 180,
#         "price": 19.99
#     },
#     {
#         "id": 2,
#         "title": "To Kill a Mockingbird",
#         "author": "Harper Lee",
#         "image": "pic2.jpeg",
#         "no_of_pages": 281,
#         "price": 24.50
#     },
#     {
#         "id": 3,
#         "title": "1984",
#         "author": "George Orwell",
#         "image": "pic3.jpeg",
#         "no_of_pages": 328,
#         "price": 22.00
#     }
# ]
# def index(request):
#    return render(request,'books/index.html', {"books": books})
#
# def show(request,id):
#     return render(request,'books/show.html', {"book": books[id-1]})


from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from .forms import BookForm

# List all books
def index(request):
    books = Book.objects.all()
    return render(request, 'books/index.html', {'books': books})

# Book detail
def show(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/show.html', {'book': book})

# Create book
def create(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = Book(
                title=form.cleaned_data['title'],
                brief=form.cleaned_data['brief'],
                image=form.cleaned_data['image'],
                no_of_pages=form.cleaned_data['no_of_pages'],
                price=form.cleaned_data['price'],
            )
            book.save()
            # form.save_m2m()
            book.authors.set(form.cleaned_data['authors'])
            return redirect('index')
    else:
        form = BookForm()
    return render(request, 'books/create.html', {'form': form})

# Update book
def edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, book_id=pk)
        if form.is_valid():
            book.title = form.cleaned_data['title']
            book.brief = form.cleaned_data['brief']
            book.no_of_pages = form.cleaned_data['no_of_pages']
            book.price = form.cleaned_data['price']
            if form.cleaned_data['image']:  # only update if new image uploaded
                book.image = form.cleaned_data['image']
            book.save()
            book.authors.set(form.cleaned_data['authors'])
            return redirect('index')
    else:
        form = BookForm(initial={
            'title': book.title,
            'brief': book.brief,
            'no_of_pages': book.no_of_pages,
            'price': book.price,
            'authors': book.authors.all(),
        }, book_id=pk)
    return render(request, 'books/edit.html', {'form': form, 'book': book})

# Delete book
def delete(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        if book.image:
            book.image.delete(save=False)

        book.delete()
        return redirect('index')

    return render(request, 'books/delete.html', {'book': book})