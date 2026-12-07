from django.db import models

from django.conf import settings

from service_categories.models import ServiceCategory,Authority

class ReportCategory(models.TextChoices) :

    ROAD_DAMAGE = 'road_damage', 'Road Damage'
    
    GARBAGE = 'garbage', 'Garbage'
    
    WATER_LEAKAGE = 'water_leakage', 'Water Leakage'
    
    STREETLIGHT = 'streetlight', 'Streetlight'
    
    DRAINAGE = 'drainage', 'Drainage'
    
    OTHER = 'other', 'Other'

class ReportStatus(models.TextChoices) :

    PENDING = 'pending', 'Pending'
    
    IN_PROGRESS = 'in_progress', 'In Progress'
    
    RESOLVED = 'resolved', 'Resolved'
    
    REJECTED = 'rejected', 'Rejected'

class PriorityChoices(models.TextChoices) :

    LOW = 'low','LOW'

    MEDIUM = 'medium','MEDIUM'

    HIGH = 'high','HIGH'

class AIAnalysisStatus(models.TextChoices) :

    PENDING = 'pending', 'Pending'

    COMPLETED = 'completed', 'Completed'
       
    FAILED = 'failed', 'Failed'

class Report(models.Model) :

    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    description = models.TextField()

    category = models.CharField(max_length=30,choices=ReportCategory.choices,default=ReportCategory.OTHER)

    ai_recommended_category = models.CharField(max_length=30,choices=ReportCategory.choices,null=True,blank=True)
    
    image = models.ImageField(upload_to='reports/',null=True,blank=True)

    location = models.CharField(max_length=255)
    
    latitude = models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)
    
    longitude = models.DecimalField(max_digits=9,decimal_places=6,null=True,blank=True)

    status = models.CharField(max_length=20,choices=ReportStatus.choices,default=ReportStatus.PENDING)

    ai_summary = models.TextField(null=True, blank=True)

    ai_image_observations = models.TextField(null=True,blank=True)

    ai_analysis_status = models.CharField(max_length=20,choices=AIAnalysisStatus.choices,default='pending')

    ai_priority = models.CharField(max_length=20,choices=PriorityChoices.choices,null=True,blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    service_category = models.ForeignKey(ServiceCategory,on_delete=models.SET_NULL,null=True,blank=True,related_name='assigned_reports')

    ai_recommended_service_category = models.ForeignKey(ServiceCategory,on_delete=models.SET_NULL,null=True,blank=True,related_name='ai_recommended_reports')

    priority = models.CharField(max_length=20,choices=PriorityChoices.choices,null=True,blank=True)

    authority = models.ForeignKey(Authority,on_delete=models.SET_NULL,null=True,blank=True,related_name='authority_reports')

    assigned_officer = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True,blank=True,related_name='assigned_reports')

    class Meta :

        verbose_name = 'Complaint'

        verbose_name_plural = 'Complaints'

        indexes = [
            models.Index(fields=['user', 'created_at']),
            models.Index(fields=['assigned_officer', 'status']),
            models.Index(fields=['authority', 'status']),
        ]

    def __str__(self) :

        return self.title
