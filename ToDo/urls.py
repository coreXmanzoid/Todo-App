from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("signup/", views.signUp, name="signup"),
    path("login/", views.loginPage, name="login"),
    path("createUser/", views.createUser, name="createUser"),
    path("authenticateUser/", views.authenticateUser, name="authenticateUser"),
    path("logout/", views.logoutUser, name="logout"),
    path("deleteUser/", views.deleteUser, name="deleteUser"),
    path("delete_account/", views.deleteUser, name="delete_account"),
    path("create_todo/", views.createTodo, name="create_todo"),
    path("complete_todo/<int:todo_id>/", views.completeTodo, name="complete_todo"),
    path("delete_todo/<int:todo_id>/", views.deleteTodo, name="delete_todo"),
]