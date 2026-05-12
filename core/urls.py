from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PlanillaViewSet

router = DefaultRouter()
router.register(r'planillas', PlanillaViewSet)

urlpatterns = [
    path('', include(router.urls)),
]