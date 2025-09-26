from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from bookings.views import MenuItemViewSet, BookingViewSet, RegistrationView
from rest_framework.authtoken.views import obtain_auth_token
from django.views.generic import TemplateView

router = routers.DefaultRouter()
router.register(r'api/menu', MenuItemViewSet, basename='menu')
router.register(r'api/bookings', BookingViewSet, basename='bookings')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('', include(router.urls)),
    path('api/registration/', RegistrationView.as_view(), name='registration'),
    path('api/token/', obtain_auth_token, name='api_token_auth'),
]
