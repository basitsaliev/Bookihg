from rest_framework import viewsets
from rest_framework.permissions import BasePermission

class ChekRolePermission(BasePermission):
    def has_permission(self, request, view,):
        return request.user.user_role == 'client'


class CreateHotelPermission(BasePermission):
    def has_permission(self, request, view,):
        return request.user.user_role == 'owner'


class DolorRoomPermission(BasePermission):
    def has_permission(self, request, view,):
        return request.user.user_role == 'owner'