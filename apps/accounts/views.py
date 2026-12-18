from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, UpdateView

from .forms import ProfileForm, RegisterForm


class RegisterView(SuccessMessageMixin, CreateView):
    form_class = RegisterForm
    template_name = "registration/register.html"
    success_url = reverse_lazy("login")
    success_message = "Konto zostało utworzone. Możesz się zalogować."


class ProfileView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    form_class = ProfileForm
    template_name = "accounts/profile.html"
    success_url = reverse_lazy("profile")
    success_message = "Profil został zaktualizowany."

    def get_object(self, queryset=None):
        return self.request.user


class HomeView(LoginRequiredMixin, View):

    def get(self, request):
        if request.user.is_client:
            return redirect("dashboard")
        return redirect("staff_orders")
