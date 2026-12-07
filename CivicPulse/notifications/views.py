from rest_framework.generics import ListAPIView,UpdateAPIView

from .serializers import NotificationSerializer,NotificationReadSerializer

from .models import Notification

from authentication.permissions import IsCitizenOrOfficer

class NotificationListView(ListAPIView) :

    serializer_class = NotificationSerializer

    permission_classes = [IsCitizenOrOfficer]

    def get_queryset(self) :

        return Notification.objects.filter(user=self.request.user)

class NotificationReadView(UpdateAPIView) :
    
    serializer_class = NotificationReadSerializer
    
    permission_classes = [IsCitizenOrOfficer]

    http_method_names = ['patch', 'head', 'options']

    def get_queryset(self) :
    
        return Notification.objects.filter(user=self.request.user)
