
from django.db import models

from authentication.models import User

from reports.models import Report

class Notification(models.Model) :

    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='notifications')

    report = models.ForeignKey(Report,on_delete=models.SET_NULL,null=True,blank=True)

    title = models.CharField(max_length=200)

    message = models.TextField()

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        verbose_name = 'Notification'
        
        verbose_name_plural = 'Notifications'
        
        ordering = ['-created_at']

    def __str__(self):

        return self.title

