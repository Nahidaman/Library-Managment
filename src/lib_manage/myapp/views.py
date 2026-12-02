from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.
from myapp.form import BookForm
from myapp.models import Book


def bookview(request):
    form = BookForm()
    return render(request, 'form.html', {'form': form})


def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.owner = request.user
            book.save()
            return redirect('list_book')
    else:
        form = BookForm()
    return render(request, 'crt.html', {'form': form})


def list_book(request):
    book = Book.objects.filter(owner=request.user)
    return render(request, 'list_book.html', {'book': book})


def update_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('list_book')
    else:
        form = BookForm(instance=book)
        return render(request, 'update.html', {'form': form})


def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect('list_book')


#-------------------------/-----------------------------

def sign_up(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('log_in')
    else:
        form = UserCreationForm()
    return render(request,'sign_up.html',{'form':form})


def log_in(request):
    if request.method == 'POST':
        form = AuthenticationForm(data = request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('list_book')
    else:
        form = AuthenticationForm()
        return render(request,'log_in.html',{'form':form})

def log_out(request):
    if request.method=='POST':
        log_out(request)
        return redirect('log_in')

