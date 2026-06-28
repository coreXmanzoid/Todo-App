from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render

from .models import Todo


@login_required(login_url="login")
def index(request):
    todos = Todo.objects.filter(user=request.user).order_by("-id")
    completed_count = todos.filter(is_completed=True).count()
    pending_count = todos.filter(is_completed=False).count()

    return render(
        request,
        "index.html",
        {
            "todos": todos,
            "completed_count": completed_count,
            "pending_count": pending_count,
        },
    )


def signUp(request):
    if request.method == "POST":
        return createUser(request)

    return render(request, "signup.html")


def loginPage(request):
    return render(request, "login.html")


def createUser(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            return render(request, "signup.html", {"error": "Please enter a username and password."})

        if User.objects.filter(username=username).exists():
            return render(request, "signup.html", {"error": "Username already exists."})

        User.objects.create_user(username=username, password=password, first_name=name)
        messages.success(request, "Account created successfully.")

        return redirect("login")
    messages.error(request, "Unable to create account. Please Try Again.")
    return redirect("signup")


def authenticateUser(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("index")

        messages.error(request, "Invalid username or password.")
        return render(request, "login.html", {"error": "Invalid username or password."})

    return redirect("login")


@login_required(login_url="login")
def logoutUser(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")


@login_required(login_url="login")
def deleteUser(request):
    user = request.user
    logout(request)
    user.delete()
    return redirect("signup")


def countTodo(user):
    total_todos = Todo.objects.filter(user=user).count()
    if total_todos > 5:
        return False
    return True


@login_required(login_url="login")
@user_passes_test(countTodo)
def createTodo(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        user = request.user
        total_todos = Todo.objects.filter(user=user).count()

        if total_todos >= 5:
            messages.error(request, "You can only have up to 5 todos at a time.")
            return redirect("index")

        if title:
            Todo.objects.create(title=title, description=description, user=user)
            messages.success(request, "Todo created successfully.")
        else:
            messages.error(request, "Please enter a title.")

        return redirect("index")

    return render(request, "create_todo.html")


@login_required(login_url="login")
def completeTodo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)
    todo.is_completed = not todo.is_completed
    todo.save()
    return redirect("index")


@login_required(login_url="login")
def deleteTodo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id, user=request.user)
    todo.delete()
    return redirect("index")
