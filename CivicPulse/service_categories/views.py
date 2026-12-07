
from rest_framework.generics import RetrieveUpdateAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied, NotFound
from rest_framework.response import Response
from rest_framework import status
from .models import OfficerServiceArea
from .serializers import OfficerServiceAreaSerializer


class OfficerServiceAreaView(RetrieveUpdateAPIView) :

    serializer_class = OfficerServiceAreaSerializer
    
    permission_classes = [IsAuthenticated]

    def check_officer(self) :

        user = self.request.user

        if user.role != 'officer' or not user.is_official_verified :

            raise PermissionDenied("Only verified officers can manage service areas.")

    def get_object(self) :

        self.check_officer()

        try :
            
            return OfficerServiceArea.objects.get(officer=self.request.user)
        
        except OfficerServiceArea.DoesNotExist :
        
            raise NotFound("No service area has been created yet.")

    def put(self, request, *args, **kwargs) :

        self.check_officer()

        service_area, created = OfficerServiceArea.objects.get_or_create(
            officer=request.user,
            defaults={'polygon': {}}
        )

        serializer = self.get_serializer(service_area,data=request.data)

        serializer.is_valid(raise_exception=True)
        
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)
