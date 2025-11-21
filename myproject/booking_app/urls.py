from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileListAPIView, UserProfileDetailAPIView, CityListAPIView, CityDetailAPIView,
                    HotelListAPIView, HotelDetailAPIView, RoomListAPIView, RoomDetailSerializer,
                    ReviewCreateSerializer,ReviewEditAPIView, BookingViewSet,
                    RoomDetailAPIView, ReviewCreateAPIView,HotelViewSet, RoomViewSet, RegisterView, LoginView, LogoutView)

router = routers.SimpleRouter()
router.register('booking', BookingViewSet)
router.register('color', HotelViewSet)
router.register('dolor', RoomViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('city/', CityListAPIView.as_view(), name='city-list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city-detail'),
    path('hotel/', HotelListAPIView.as_view(), name='hotel-list'),
    path('hotel/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel-detail'),
    path('room/', RoomListAPIView.as_view(), name='room-list'),
    path('room/<int:pk>/', RoomDetailAPIView.as_view(), name='room-detail'),
    path('user/', UserProfileListAPIView.as_view(), name='user-profile-list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user-profile-detail'),
    path('review/', ReviewCreateAPIView.as_view(), name='review-create'),
    path('review/<int:pk>/', ReviewEditAPIView.as_view(), name='review-edit'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]