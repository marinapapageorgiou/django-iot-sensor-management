from django.http import HttpResponse
from django.db import transaction
from rest_framework import viewsets
from rest_framework.exceptions import ValidationError

from .models import Device, Sensor, SensorMeasurement, SensorAlert

from .serializers import (
    DeviceSerializer,
    SensorSerializer,
    SensorMeasurementSerializer,
    SensorAlertSerializer
)


def home(request):
    return HttpResponse("Welcome to my IoT project!")


class DeviceViewSet(viewsets.ModelViewSet):
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer


class SensorViewSet(viewsets.ModelViewSet):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer


class SensorMeasurementViewSet(viewsets.ModelViewSet):
    queryset = SensorMeasurement.objects.all().order_by("-created_at")
    serializer_class = SensorMeasurementSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        sensor_id = self.request.query_params.get("sensor")

        if sensor_id is not None:
            try:
                queryset = queryset.filter(sensor_id=int(sensor_id))
            except ValueError:
                raise ValidationError("Invalid sensor ID")

        return queryset

    def perform_create(self, serializer):
        with transaction.atomic():
            measurement = serializer.save()

            sensor = measurement.sensor
            sensor.value = measurement.value
            sensor.save(update_fields=["value"])

            if sensor.max_threshold is not None and measurement.value > sensor.max_threshold:
                SensorAlert.objects.create(
                    measurement=measurement,
                    alert_type="HIGH",
                    threshold=sensor.max_threshold
                )

            elif sensor.min_threshold is not None and measurement.value < sensor.min_threshold:
                SensorAlert.objects.create(
                    measurement=measurement,
                    alert_type="LOW",
                    threshold=sensor.min_threshold
                )


class SensorAlertViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SensorAlert.objects.all().order_by("-created_at")
    serializer_class = SensorAlertSerializer