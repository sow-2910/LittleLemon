from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from restaurant.views import BookingViewSet


router = DefaultRouter(trailing_slash=False)

router.register(
    r'tables',
    BookingViewSet,
    basename='booking-tables'
)


urlpatterns = [
    path('admin/', admin.site.urls),

    # Existing restaurant URLs
    path('restaurant/', include('restaurant.urls')),

    # New booking ViewSet routes
    path('restaurant/booking/', include(router.urls)),

    # Preserve existing root URLs
    path('', include('restaurant.urls')),

    #Djoser authentication URLs 
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
]