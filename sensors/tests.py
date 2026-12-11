from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase
from rest_framework import status

from .models import Device, Sensor, SensorMeasurement, SensorAlert


class SensorAPITest(APITestCase):

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testuser"
        )

        self.token = Token.objects.create(user=self.user)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Token {self.token.key}"
        )

        self.device = Device.objects.create(
            name="Test Device",
            location="Ioannina"
        )

        self.sensor = Sensor.objects.create(
            name="Temperature",
            device=self.device,
            min_threshold=10,
            max_threshold=30
        )

    def test_high_temperature_alert(self):
        response = self.client.post(
            "/api/measurements/",
            {
                "sensor": self.sensor.id,
                "value": 40
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(SensorMeasurement.objects.count(), 1)
        self.assertEqual(SensorAlert.objects.count(), 1)
        self.assertEqual(SensorAlert.objects.first().alert_type, "HIGH")

        self.sensor.refresh_from_db()
        self.assertEqual(self.sensor.value, 40)

    def test_unauthenticated_access(self):
        self.client.credentials()

        response = self.client.get("/api/devices/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_access(self):
        response = self.client.get("/api/devices/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_invalid_device_name(self):
        response = self.client.post(
            "/api/devices/",
            {
                "name": "AB",
                "location": "Athens"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn("name", response.data)