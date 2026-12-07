from django.db import models

from service_categories.models import Authority

from django.contrib.auth.models import AbstractUser
# Create your models here.

class RoleChoices(models.TextChoices) :

    ADMIN = 'admin','Admin'

    CITIZEN = 'citizen','Citizen'

    OFFICER = 'officer','Officer'

class User(AbstractUser) :

    role = models.CharField(max_length=20,choices=RoleChoices.choices,default=RoleChoices.CITIZEN)

    authority = models.ForeignKey(Authority,on_delete=models.SET_NULL,null=True,blank=True,related_name='officials')

    is_official_verified = models.BooleanField(default=False)

    class Meta  :

        verbose_name = 'User'

        verbose_name_plural = 'Users'



