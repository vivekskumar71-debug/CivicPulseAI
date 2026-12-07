from django.db import models

from django.conf import settings

class ServiceCategoryChoices(models.TextChoices) :

    ROADS = 'roads', 'Roads'
    
    SANITATION = 'sanitation', 'Sanitation'
    
    WATER_SUPPLY = 'water_supply', 'Water Supply'
    
    ELECTRICAL = 'electrical', 'Electrical'
    
    DRAINAGE = 'drainage', 'Drainage'

class ServiceCategory(models.Model) :

    name = models.CharField(max_length=100,choices=ServiceCategoryChoices.choices,unique=True)
    
    description = models.TextField(null=True, blank=True)

    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta :

        verbose_name = 'Service Category'
        
        verbose_name_plural = 'Service Categories'

    def __str__(self) :

        return self.get_name_display()


class Authority(models.Model) :

    name = models.CharField(max_length=150, unique=True)
    
    description = models.TextField(null=True, blank=True)
    
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta :

        verbose_name = 'Authority'
        
        verbose_name_plural = 'Authorities'

    def __str__(self) :

        return self.name

class OfficerServiceArea(models.Model) :

    officer = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='service_area')

    polygon = models.JSONField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    updated_at = models.DateTimeField(auto_now=True)

    class Meta :

        verbose_name = 'Officer Service Area'
        
        verbose_name_plural = 'Officer Service Areas'

    def __str__(self) :

        return f"Service Area - {self.officer.username}"
