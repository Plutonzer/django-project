from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .forms import UsernameForm
from .models import Visitor
from django.contrib import messages



# Create your views here.

def hello(request):
    return HttpResponse("Hello, Django!")

def greet(request, name):
    age = request.GET.get("age")

    if name is None or name == "":
        return HttpResponse("Name is required")

    if age is None or age == "":
        return HttpResponse(f"{name}, age is required")

    try:
        age = int(age)
        if age < 18:
            return HttpResponse("You must be at least 18 years old")

    except ValueError:
        return HttpResponse("Age must be a number")

    return HttpResponse(f"Hello, {name}! You are {age} years old.")


def index(request):
    username = None
    visitors = Visitor.objects.order_by("-created_at")

    q = request.GET.get("q")
    if q:
        visitors = visitors.filter(name__icontains=q)
    


    if request.method == "POST":
        form = UsernameForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            Visitor.objects.create(name=username)
            messages.success(request, "Successfully created user")
            return redirect("/")

    else:
        form = UsernameForm()



    return render(request, "myapp/index.html",
                  {"username": username,
                  "form": form,
                    "visitors": visitors,
                    "q": q}
                  )


def about(request):
    return render(request, "myapp/about.html")


def search(request):
    q = request.GET.get("q")
    return HttpResponse(f"Searching for: {q}")


def shop(request):
    product = request.GET.get("product")
    quantity = request.GET.get("quantity")

    if product is None:
        return HttpResponse("No product provided")

    if quantity is None:
        return HttpResponse("No quantity provided")

    return HttpResponse(f"Product: {product}, quantity: {quantity}")


def orders(request):
    if request.method == "GET":
        return HttpResponse("Showing orders")

    if request.method == "POST":
        product = request.POST.get("product")
        return HttpResponse(f"Creating order for: {product}")


def visitor_detail(request, visitor_id):
    visitor = get_object_or_404(Visitor, id=visitor_id)
    return render(request, "myapp/visitor_detail.html", {"visitor": visitor})