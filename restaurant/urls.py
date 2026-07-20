from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.MenuList.as_view(), name='menu-list'),
    path('menu/<int:pk>/', views.MenuDetail.as_view(), name='menu-detail'),

    path('booking/', views.BookingList.as_view(), name='booking-list'),
    path('booking/<int:pk>/', views.BookingDetail.as_view(), name='booking-detail'),
]