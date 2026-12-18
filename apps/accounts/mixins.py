from django.contrib.auth.mixins import UserPassesTestMixin

from .models import User


class RoleRequiredMixin(UserPassesTestMixin):
    """Niezalogowany -> przekierowanie do logowania, zła rola -> 403."""

    allowed_roles: tuple = ()

    def test_func(self):
        user = self.request.user
        return user.is_authenticated and user.role in self.allowed_roles


class ClientRequiredMixin(RoleRequiredMixin):
    allowed_roles = (User.Role.CLIENT,)


class StaffRequiredMixin(RoleRequiredMixin):
    allowed_roles = (User.Role.EMPLOYEE, User.Role.ADMIN)


class AdminRequiredMixin(RoleRequiredMixin):
    allowed_roles = (User.Role.ADMIN,)
