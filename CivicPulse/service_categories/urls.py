from django.urls import path

from .views import OfficerServiceAreaView

urlpatterns = [
    path('my-area/', OfficerServiceAreaView.as_view(), name='officer_service_area'),
]
