"""
Week 6: Custom Permissions - Controlling API Access

DRF provides built-in permission classes, but you often need custom logic.
This module demonstrates creating custom permission classes.

Permission classes are checked:
1. Before the view runs (has_permission)
2. Before accessing a specific object (has_object_permission)
"""

from rest_framework import permissions


class IsStaffOrReadOnly(permissions.BasePermission):
    """
    Custom permission: Staff can do anything, others can only read.
    
    Use Case: Allow public read access but restrict modifications to staff.
    
    Permission Flow:
    - GET, HEAD, OPTIONS → Always allowed (safe methods)
    - POST, PUT, PATCH, DELETE → Only for staff users
    """
    
    def has_permission(self, request, view):
        """
        Check if user has permission to access the view.
        Called for ALL requests before the view runs.
        """
        # Allow read-only methods for anyone
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Write methods require staff status
        return request.user and request.user.is_staff


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Custom permission: Only owner or admin can modify an object.
    
    Use Case: Users can only edit their own profile/data.
    
    Note: This requires the object to have an 'owner' or 'user' field.
    """
    
    def has_permission(self, request, view):
        """View-level permission: Must be authenticated."""
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        """
        Object-level permission: Check ownership.
        Called when accessing a specific object (retrieve, update, delete).
        """
        # Admins can do anything
        if request.user.is_staff:
            return True
        
        # Read-only access for authenticated users
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Check if user owns the object
        # Adjust the attribute based on your model (owner, user, created_by, etc.)
        if hasattr(obj, 'owner'):
            return obj.owner == request.user
        if hasattr(obj, 'user'):
            return obj.user == request.user
        
        return False


class IsAdminOrCreateOnly(permissions.BasePermission):
    """
    Custom permission: Anyone can create (POST), only admin can list/modify.
    
    Use Case: Public registration endpoint where users can sign up,
    but only admins can view all registrations.
    """
    
    def has_permission(self, request, view):
        # Anyone can create (POST)
        if request.method == 'POST':
            return True
        
        # Other methods require admin
        return request.user and request.user.is_staff


class ReadOnlyPermission(permissions.BasePermission):
    """
    Custom permission: Read-only access for everyone.
    
    Use Case: Public API endpoints that should never allow modifications.
    """
    
    def has_permission(self, request, view):
        return request.method in permissions.SAFE_METHODS


class IsAuthenticatedAndVerified(permissions.BasePermission):
    """
    Custom permission: User must be authenticated AND verified.
    
    Use Case: Require email verification before allowing API access.
    
    Note: This assumes a custom User model or profile with an 'is_verified' field.
    """
    message = "You must verify your email before accessing this resource."
    
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Check for verification (adjust based on your user model)
        # This is a placeholder - implement based on your verification system
        if hasattr(request.user, 'is_verified'):
            return request.user.is_verified
        
        # If no verification system, just check authentication
        return True


class DenyAll(permissions.BasePermission):
    """
    Custom permission: Deny all access.
    
    Use Case: Temporarily disable an endpoint, or use as a placeholder.
    """
    message = "This endpoint is currently disabled."
    
    def has_permission(self, request, view):
        return False


class AllowCreateReadUpdateDeleteByRole(permissions.BasePermission):
    """
    Complex permission: Different actions allowed based on user role.
    
    Demonstrates how to implement fine-grained CRUD permissions.
    
    Rules:
    - CREATE: Authenticated users
    - READ: Anyone
    - UPDATE: Owner or Staff
    - DELETE: Admin only
    """
    
    def has_permission(self, request, view):
        # Read: Anyone
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Create: Authenticated users
        if request.method == 'POST':
            return request.user and request.user.is_authenticated
        
        # Update/Delete: Must be authenticated (object-level check will follow)
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Read: Anyone
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Delete: Admin only
        if request.method == 'DELETE':
            return request.user.is_staff
        
        # Update: Owner or Staff
        if request.method in ['PUT', 'PATCH']:
            if request.user.is_staff:
                return True
            if hasattr(obj, 'owner'):
                return obj.owner == request.user
            if hasattr(obj, 'user'):
                return obj.user == request.user
        
        return False
