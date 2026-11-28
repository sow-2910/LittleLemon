from django.urls import path
from . import views
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('', views.index, name='index'),

    # Existing Booking API
    path('booking/', views.BookingView.as_view(), name='booking'),

    # Menu API
    path('menu/items', views.MenuItemView.as_view(), name='menu-items'),

    path(
        'menu/items/<int:pk>',
        views.SingleMenuItemView.as_view(),
        name='single-menu-item'
    ),
    path('api-token-auth/', obtain_auth_token, name='api-token-auth'),
]