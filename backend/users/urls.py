from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserListCreateAPI, UserUpdateDeleteAPI

# router = DefaultRouter()
# router.register(r'users', UserListCreateAPI)

urlpatterns = [
    # path('', include(router.urls)),
    path('users/', UserListCreateAPI.as_view()),
    path('users/<int:id>/', UserUpdateDeleteAPI.as_view()),
] 
 