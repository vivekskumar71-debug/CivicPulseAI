from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission) :

    def has_permission(self,request,view) :

        return bool(request.user and request.user.is_authenticated and request.user.role=='admin')

class IsCitizen(BasePermission):

    def has_permission(self, request, view) :

        return bool(request.user and request.user.is_authenticated and request.user.role == 'citizen')

class IsOfficer(BasePermission) :

    def has_permission(self, request, view) :

        return bool(request.user and request.user.is_authenticated and request.user.role == 'officer'and request.user.is_official_verified)

class IsCitizenOrOfficer(BasePermission) :

    def has_permission(self, request, view) :

        return bool(
            request.user
            and request.user.is_authenticated
            and (request.user.role == 'citizen'or (request.user.role == 'officer' and request.user.is_official_verified)
            )
        )