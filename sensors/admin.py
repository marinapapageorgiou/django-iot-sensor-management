from django.contrib import admin
from .models import Device, Sensor, SensorMeasurement, SensorAlert

# OLD
#admin.site.register(Device)
#admin.site.register(Sensor)


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "is_active")
    search_fields = ("name", "location")
    list_filter = ("is_active",)

    actions = ["deactivate_devices"]

    @admin.action(
        description="Deactivate selected devices",
        permissions=["change"]
    )
    def deactivate_devices(self, request, queryset):
        queryset.update(is_active=False)


@admin.register(Sensor)
class SensorAdmin(admin.ModelAdmin):
    list_display = ("name", "value", "device")
    search_fields = ("name",)
    list_filter = ("device",)


@admin.register(SensorMeasurement)
class SensorMeasurementAdmin(admin.ModelAdmin):
    list_display = ("sensor", "value", "created_at")
    list_filter = ("sensor", "created_at")
    search_fields = ("sensor__name",)
    ordering = ("-created_at",)


@admin.register(SensorAlert)
class SensorAlertAdmin(admin.ModelAdmin):
    list_display = ("measurement", "alert_type", "threshold", "created_at")
    list_filter = ("alert_type", "created_at")
    search_fields = ("measurement__sensor__name",)
    ordering = ("-created_at",)