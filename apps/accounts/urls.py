from django.urls import path

from . import views

urlpatterns = [
    path("rejestracja/", views.RegisterView.as_view(), name="register"),
    path("profil/", views.ProfileView.as_view(), name="profile"),
    path("panel/", views.HomeView.as_view(), name="home"),
]
