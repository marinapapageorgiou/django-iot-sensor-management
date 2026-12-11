from django.db import models

# table1 at DB
# 4 pedia (id, name, location, is_active)
class Device(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    description = models.CharField(max_length=200, blank=True, default="")
    serial_number = models.CharField(max_length=50, blank=True, default="")

    def __str__(self):
        return self.name

# table2 at DB
# 4 pedia (id, name, value, device_id)
class Sensor(models.Model):
    name = models.CharField(max_length=100)
    value = models.FloatField(default=0)

    min_threshold = models.FloatField(null=True, blank=True)
    max_threshold = models.FloatField(null=True, blank=True)

    device = models.ForeignKey(
        Device,
        on_delete=models.CASCADE,
        related_name="sensors"
    )

    def __str__(self):
        return self.name


# table3 at DB
class SensorMeasurement(models.Model):
    sensor = models.ForeignKey(
        Sensor,
        on_delete=models.CASCADE,
        related_name="measurements"
    )
    value = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sensor.name}: {self.value}"


# table4 at DB
class SensorAlert(models.Model):
    measurement = models.OneToOneField(
        SensorMeasurement,
        on_delete=models.CASCADE,
        related_name="alert"
    )

    alert_type = models.CharField(
        max_length=5,
        choices=[
            ("LOW", "Below minimum"),
            ("HIGH", "Above maximum")
        ]
    )

    threshold = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.measurement.sensor.name}: {self.alert_type}"