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

from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg, Min, Max
import math


def home(request):
    return HttpResponse("Welcome to my IoT project!")


class DeviceViewSet(viewsets.ModelViewSet):
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        location = self.request.query_params.get("location")

        if location:
            queryset = queryset.filter(location__iexact=location)

        return queryset

    @action(detail=False, methods=["get"])
    def active(self, request):
        devices = self.get_queryset().filter(is_active=True)
        serializer = self.get_serializer(devices, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["get"])
    def sensors(self, request, pk=None):
        device = self.get_object()
        sensors = device.sensors.all()
        serializer = SensorSerializer(sensors, many=True)
        return Response(serializer.data)

class SensorViewSet(viewsets.ModelViewSet):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer

    @action(detail=False, methods=["get"])
    def count(self, request):
        total = self.get_queryset().count()
        return Response({"total": total})

    @action(detail=True, methods=["get"])
    def measurements(self, request, pk=None):
        sensor = self.get_object()
        measurements = SensorMeasurement.objects.filter(
            sensor=sensor
        ).order_by("-created_at")

        serializer = SensorMeasurementSerializer(
            measurements, many=True
        )
        return Response(serializer.data)

    @action(detail=True, methods=["get"])
    def statistics(self, request, pk=None):
        sensor = self.get_object()

        stats = SensorMeasurement.objects.filter(
            sensor=sensor
        ).aggregate(
            average=Avg("value"),
            minimum=Min("value"),
            maximum=Max("value")
        )

        return Response(stats)


class SensorMeasurementViewSet(viewsets.ModelViewSet):
    queryset = SensorMeasurement.objects.all().order_by("-created_at")
    serializer_class = SensorMeasurementSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        sensor_id = self.request.query_params.get("sensor")
        min_value = self.request.query_params.get("min_value")

        if sensor_id is not None:
            try:
                queryset = queryset.filter(sensor_id=int(sensor_id))
            except ValueError:
                raise ValidationError("Invalid sensor ID")

        if min_value is not None:
            try:
                min_value = float(min_value)

                if not math.isfinite(min_value):
                    raise ValueError

                queryset = queryset.filter(value__gte=min_value)

            except ValueError:
                raise ValidationError("Invalid minimum value")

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