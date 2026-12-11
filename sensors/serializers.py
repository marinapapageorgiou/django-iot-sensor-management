from rest_framework import serializers
from .models import Device, Sensor, SensorMeasurement, SensorAlert


class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = "__all__"

    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError(
                "Device name must contain at least 3 characters."
            )
        return value


class SensorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sensor
        fields = "__all__"

    def validate(self, attrs):
        min_threshold = attrs.get(
            "min_threshold",
            getattr(self.instance, "min_threshold", None)
        )

        max_threshold = attrs.get(
            "max_threshold",
            getattr(self.instance, "max_threshold", None)
        )

        if min_threshold is not None and max_threshold is not None:
            if min_threshold > max_threshold:
                raise serializers.ValidationError(
                    "Minimum threshold cannot exceed maximum threshold."
                )

        return attrs


class SensorMeasurementSerializer(serializers.ModelSerializer):
    class Meta:
        model = SensorMeasurement
        fields = "__all__"


class SensorAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = SensorAlert
        fields = "__all__"