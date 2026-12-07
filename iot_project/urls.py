from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from sensors.views import (
    home,
    DeviceViewSet,
    SensorViewSet,
    SensorMeasurementViewSet,
    SensorAlertViewSet
)

router = DefaultRouter()

router.register("devices", DeviceViewSet)
router.register("sensors", SensorViewSet)
router.register("measurements", SensorMeasurementViewSet)
router.register("alerts", SensorAlertViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),
    path("api/", include(router.urls)),
]