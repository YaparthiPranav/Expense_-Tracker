from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_page, name="home"),
    path('signup/', views.signup_page, name="signup"),
    path('login/', views.login_page, name="login"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('add/', views.add_expense, name="add_expense"),
    path('edit/<int:id>/', views.edit_expense, name="edit_expense"),
    path('delete/<int:id>/', views.delete_expense, name="delete_expense"),
    path('logout/', views.logout_page, name="logout"),
]