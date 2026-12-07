# IoT Device & Sensor Management System

A RESTful backend application for managing IoT devices, 
monitoring sensor measurements, and automatically generating 
alerts when predefined thresholds are exceeded.

## Features

- IoT device management
- Sensor management
- Historical sensor measurements
- Automatic threshold-based alerts
- REST API with CRUD operations
- Token-based authentication
- Input data validation
- Atomic database transactions
- Customized Django Admin panel
- Automated API tests
- Environment-based configuration

## Technologies

- Python
- Django
- Django REST Framework
- SQLite
- Postman
- Git

## Database Architecture

```mermaid
erDiagram
    DEVICE ||--o{ SENSOR : contains
    SENSOR ||--o{ SENSOR_MEASUREMENT : records
    SENSOR_MEASUREMENT ||--o| SENSOR_ALERT : triggers
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/devices/ | List devices |
| POST | /api/devices/ | Create a device |
| GET | /api/devices/{id}/ | Retrieve a device |
| PUT/PATCH | /api/devices/{id}/ | Update a device |
| DELETE | /api/devices/{id}/ | Delete a device |
| GET | /api/sensors/ | List sensors |
| POST | /api/sensors/ | Create a sensor |
| GET | /api/measurements/ | List measurements |
| POST | /api/measurements/ | Submit a measurement |
| GET | /api/measurements/?sensor=1 | Filter measurements |
| GET | /api/alerts/ | List generated alerts |

## Installation

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local .env file with a generated secret key:

```bash
python -c "from pathlib import Path; from django.core.management.utils import get_random_secret_key; Path('.env').write_text('DJANGO_SECRET_KEY=' + get_random_secret_key() + '\nDJANGO_DEBUG=True\n', encoding='utf-8')"
```

See .env.example for the required configuration.

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Create a superuser

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

## Access the Application

- Home: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- REST API: http://127.0.0.1:8000/api/

## API Authentication

Generate a token for your user:

```bash
python manage.py drf_create_token your_username
```

Replace your_username with your actual username.

Include the following header in API requests:

```text
Authorization: Token YOUR_TOKEN
```

## Example Sensor Measurement

POST /api/measurements/

```json
{
    "sensor": 1,
    "value": 40.0
}
```

The sensor must already exist.

The system stores the measurement, updates the sensor's 
current value, and generates an alert if a configured 
threshold is exceeded.

These operations are performed within an atomic 
database transaction.

## Running Tests

```bash
python manage.py test sensors
```

## Project Structure

```text
django_iot_practice/
├── iot_project/
│   ├── settings.py
│   └── urls.py
├── sensors/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── admin.py
│   └── tests.py
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Project Status

Educational backend project developed to explore Django, 
REST API development, database management, authentication, 
and IoT monitoring workflows.

Designed for local development and demonstration purposes.

## Author

Marina Papageorgiou