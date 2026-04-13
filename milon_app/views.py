
from django.shortcuts import render, redirect
from .models import BookModel, LibraryModel
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from .models import *

# ---------------- authicantions ----------------

def registerPage(request):

    if request.method == "POST":
        r_username = request.POST.get('username')
        r_email = request.POST.get('email')
        r_contact = request.POST.get('contact')
        r_password = request.POST.get('password')
        r_confirm_password = request.POST.get('confirm_password')

        user_check = UserModel.objects.filter(username=r_username).exists()

        if user_check:
            return HttpResponse("User already exists")

        else:
            if r_password == r_confirm_password:
                UserModel.objects.create_user(
                    username=r_username,
                    email=r_email,
                    contact=r_contact,
                    password=r_password
                )
                return redirect('login')
          

    return render(request, 'register.html')

def loginPage(request):
      if request.method == "POST":
            r_username = request.POST.get('username')
            r_password = request.POST.get('password')

            user = authenticate(request, username=r_username, password= r_password)

            if user:
                  login(request,user)
                  return redirect("library")
      
      return render(request,'login.html')

def logoutPage(request):
      logout(request)
      return redirect('login')
   

# @login_required


# ---------------- BOOK ----------------

def book_view(request):
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        category = request.POST.get('category')
        published_date = request.POST.get('published_date')

        BookModel.objects.create(
            title=title,
            author=author,
            category=category,
            published_date=published_date
        )
        return redirect('book')

    books = BookModel.objects.all()
    return render(request, 'book.html', {'books': books})


def book_delete(request, id):
    book = BookModel.objects.get(id=id)
    book.delete()
    return redirect('book')


def book_update(request, id):
    book = BookModel.objects.get(id=id)

    if request.method == "POST":
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.category = request.POST.get('category')
        book.published_date = request.POST.get('published_date')
        book.save()
        return redirect('book')

    books = BookModel.objects.all()
    return render(request, 'book.html', {'books': books, 'edit_book': book})


# ---------------- LIBRARY ----------------

def library_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        location = request.POST.get('location')
        total_books = request.POST.get('total_books')

        LibraryModel.objects.create(
            name=name,
            location=location,
            total_books=total_books
        )
        return redirect('library')

    libraries = LibraryModel.objects.all()
    return render(request, 'library.html', {'libraries': libraries})


def library_delete(request, id):
    lib = LibraryModel.objects.get(id=id)
    lib.delete()
    return redirect('library')


def library_update(request, id):
    lib = LibraryModel.objects.get(id=id)

    if request.method == "POST":
        lib.name = request.POST.get('name')
        lib.location = request.POST.get('location')
        lib.total_books = request.POST.get('total_books')
        lib.save()
        return redirect('library')

    libraries = LibraryModel.objects.all()
    return render(request, 'library.html', {'libraries': libraries, 'edit_lib': lib})