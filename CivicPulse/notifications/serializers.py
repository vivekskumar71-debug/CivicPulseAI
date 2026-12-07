from rest_framework import serializers

from .models import Notification


class NotificationSerializer(serializers.ModelSerializer) :

    class Meta :

        model = Notification
        
        fields = [
            'id',
            'report',
            'title',
            'message',
            'is_read',
            'created_at',
        ]

class NotificationReadSerializer(serializers.ModelSerializer) :

    class Meta :
    
        model = Notification
    
        fields = ['is_read']