from django.urls import path

from .views import ReportCreateView,ReportListView,ReportDetailView,OfficerReportListView,OfficerReportUpdateView,AdminReportListView,AdminReportAssignView,AdminReportAuthorityView

urlpatterns = [
    path('create/', ReportCreateView.as_view(), name='report_create'),
    path('my-reports/', ReportListView.as_view(), name='my_reports'),
    path('my-reports/<int:pk>/', ReportDetailView.as_view(), name='report_detail'),
    path('officer-reports/', OfficerReportListView.as_view(), name='officer_reports'),
    path('officer-reports/<int:pk>/update/',OfficerReportUpdateView.as_view(),name='officer_report_update'),
    path('admin-reports/', AdminReportListView.as_view(), name='admin_reports'),
    path('admin-reports/<int:pk>/assign/',AdminReportAssignView.as_view(),name='admin_report_assign'),
    path('admin-reports/<int:pk>/authority/',AdminReportAuthorityView.as_view(),name='admin_report_authority'),

]