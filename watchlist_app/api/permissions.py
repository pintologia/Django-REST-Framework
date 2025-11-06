from rest_framework import permissions


class IsAdminOrReadOnly(permissions.IsAdminUser):
    
    def has_permission(self, request, view):
        admin_permission = bool(request.user and request.user.is_staff)
        return request.method == "GET" or admin_permission  ##Se a requisição for GET ou o user for admin, retorna true.

#Only review_owner can edit it
class IsRevewiUserOrReadyOnly(permissions.BasePermission):
    
    def has_object_permission(self, request, view, obj):
        
        if request.method in permissions.SAFE_METHODS:
            return True
        else:
            #check this condition
            return obj.review_user == request.user or request.user.is_staff
    
    
    
    

 

#Essa permissão (AdminOrReadOnly) permite leitura (GET) para todos,
#mas bloqueia escrita/modificação (POST, PUT, DELETE) para quem não é administrador
