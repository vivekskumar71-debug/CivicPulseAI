from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView

from .serializers import ReportSerializer,OfficerReportUpdateSerializer,AdminReportAssignSerializer,OfficerReportSerializer,AdminReportSerializer,AdminReportAuthoritySerializer,CitizenReportDetailSerializer

from authentication.permissions import IsCitizen,IsOfficer,IsAdmin

from .models import Report

from notifications.models import Notification

from ai_services.report_analyzer import analyze_report

class ReportCreateView(CreateAPIView) :

    serializer_class = ReportSerializer

    permission_classes = [IsCitizen]

    def perform_create(self, serializer) :
        
        report = serializer.save(user=self.request.user)

        try :

            analyze_report(report.id)
        
        except Exception as error :

            print("AI analysis failed:", error)

class ReportListView(ListAPIView) :

    serializer_class = CitizenReportDetailSerializer

    permission_classes = [IsCitizen]

    def get_queryset(self) :

        return Report.objects.filter(user=self.request.user)

class ReportDetailView(RetrieveAPIView) :

    serializer_class = CitizenReportDetailSerializer
    
    permission_classes = [IsCitizen]

    def get_queryset(self) :

        return Report.objects.filter(user=self.request.user)

class OfficerReportListView(ListAPIView) :

    serializer_class = OfficerReportSerializer
    
    permission_classes = [IsOfficer]

    def get_queryset(self) :
    
        return Report.objects.filter(assigned_officer=self.request.user)

class OfficerReportUpdateView(UpdateAPIView) :
    
    serializer_class = OfficerReportUpdateSerializer
    
    permission_classes = [IsOfficer]

    def get_queryset(self) :
    
        return Report.objects.filter(assigned_officer=self.request.user)

    def perform_update(self, serializer) :

        old_status = serializer.instance.status

        report = serializer.save()

        if old_status != report.status :
        
            Notification.objects.create(
                user=report.user,
                report=report,
                title="Complaint Status Updated",
                message=f"Your complaint '{report.title}' has been updated. Current status: {report.get_status_display()}."
            )

class AdminReportListView(ListAPIView) :

    serializer_class = AdminReportSerializer
    
    permission_classes = [IsAdmin]

    queryset = Report.objects.all()

class AdminReportAssignView(UpdateAPIView) :

    serializer_class = AdminReportAssignSerializer
    
    permission_classes = [IsAdmin]
    
    queryset = Report.objects.all()

    def perform_update(self, serializer) :

        old_officer = serializer.instance.assigned_officer

        report = serializer.save()

        new_officer = report.assigned_officer

        if old_officer != new_officer :

            if old_officer :

                Notification.objects.create(
                    user=old_officer,
                    report=report,
                    title="Complaint Assignment Removed",
                    message=f"The complaint '{report.title}' is no longer assigned to you."
                )

            if new_officer :
            
                Notification.objects.create(
                    user=new_officer,
                    report=report,
                    title="New Complaint Assigned",
                    message=f"The complaint '{report.title}' has been assigned to you."
            )

class AdminReportAuthorityView(UpdateAPIView) :

    serializer_class = AdminReportAuthoritySerializer

    permission_classes = [IsAdmin]

    queryset = Report.objects.all()

    def perform_update(self, serializer) :

        report = serializer.instance

        old_authority = report.authority

        old_officer = report.assigned_officer

        new_authority = serializer.validated_data.get('authority', old_authority)

        if old_authority != new_authority :

            serializer.save(assigned_officer=None)

            if old_officer :

                Notification.objects.create(
                    user=old_officer,
                    report=report,
                    title="Complaint Assignment Removed",
                    message=f"The authority for complaint '{report.title}' has changed. This complaint is no longer assigned to you."
                )
        else :

            serializer.save()

