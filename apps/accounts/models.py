from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import UserManager as DjangoUserManager
from django.db import models


class UserManager(DjangoUserManager):
    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault("role", "admin")
        return super().create_superuser(username, email, password, **extra_fields)


class User(AbstractUser):

    class Role(models.TextChoices):
        CLIENT = "client", "Klient"
        EMPLOYEE = "employee", "Pracownik"
        ADMIN = "admin", "Administrator"

    role = models.CharField("rola", max_length=10, choices=Role.choices, default=Role.CLIENT)

    objects = UserManager()

    @property
    def is_client(self):
        return self.role == self.Role.CLIENT

    @property
    def is_staff_member(self):
        """Pracownik lub administrator (dostęp do panelu obsługi)."""
        return self.role in (self.Role.EMPLOYEE, self.Role.ADMIN)

    @property
    def is_admin_role(self):
        return self.role == self.Role.ADMIN

    def save(self, *args, **kwargs):
        self.is_staff = self.is_superuser = self.role == self.Role.ADMIN
        super().save(*args, **kwargs)
