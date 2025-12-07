# WonderBit Weather API Assignment

A RESTful API built with Django and Django REST Framework for managing favourite cities and retrieving weather information.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set up environment (copy env.example to .env and add your WEATHER_API_KEY)

# 3. Run migrations
python manage.py migrate

# 4. Seed initial data (optional)
python manage.py seed_cities

# 5. Start the server
python manage.py runserver
```

Then visit `http://localhost:8000/api/cities/` to see the API in action!

## Overview

This API allows users to:
- Add favourite cities (e.g., Amsterdam, Paris)
- List all favourite cities
- Get details of a single favourite city
- Retrieve weather information for a favourite city on a selected date

## Project Structure

```
weather_api/
├── weather_api/          # Main Django project
│   ├── settings.py       # Django settings with environment variable configuration
│   ├── urls.py           # Root URL configuration
│   └── wsgi.py           # WSGI configuration
├── cities/               # Cities app
│   ├── models.py         # City model
│   ├── serializers.py    # DRF serializers
│   ├── views.py          # ViewSets for API endpoints
│   ├── services.py       # Weather service for external API integration
│   ├── urls.py           # App URL routing
│   └── admin.py          # Django admin configuration
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose configuration
├── .env.example          # Example environment variables
└── README.md             # This file
```

## Features

### City Management
- **Add a city**: POST request to create a new favourite city
- **List cities**: GET request to retrieve all favourite cities
- **Get city details**: GET request to retrieve a specific city by ID
- **Update city**: PUT/PATCH request to update city information
- **Delete city**: DELETE request to remove a city

### Weather Information
- **Get weather**: GET request to retrieve weather for a city on a specific date
- Supports both current weather and historical weather data
- Integrates with WeatherAPI.com for real-time weather data

## API Endpoints

### Base URL
All endpoints are prefixed with `/api/`

### Cities Endpoints

#### List all cities
```
GET /api/cities/
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Amsterdam",
    "country": "Netherlands",
    "created_at": "2025-01-15T10:00:00Z",
    "updated_at": "2025-01-15T10:00:00Z"
  }
]
```

#### Get single city
```
GET /api/cities/{id}/
```

**Response:**
```json
{
  "id": 1,
  "name": "Amsterdam",
  "country": "Netherlands",
  "created_at": "2025-01-15T10:00:00Z",
  "updated_at": "2025-01-15T10:00:00Z"
}
```

#### Add a city
```
POST /api/cities/
Content-Type: application/json

{
  "name": "Paris",
  "country": "France"
}
```

**Response:**
```json
{
  "id": 2,
  "name": "Paris",
  "country": "France",
  "created_at": "2025-01-15T10:05:00Z",
  "updated_at": "2025-01-15T10:05:00Z"
}
```

#### Update a city
```
PUT /api/cities/{id}/
PATCH /api/cities/{id}/
Content-Type: application/json

{
  "name": "Paris",
  "country": "France"
}
```

#### Delete a city
```
DELETE /api/cities/{id}/
```

### Weather Endpoints

#### Get weather for a city
```
GET /api/cities/{id}/weather/?date=2025-01-01
```

**Query Parameters:**
- `date` (optional): Date in YYYY-MM-DD format. If not provided, returns current weather.

**Response:**
```json
{
  "city_id": 1,
  "city_name": "Amsterdam",
  "date": "2025-01-01",
  "temperature_c": 8.5,
  "temperature_f": 47.3,
  "condition": "Partly Cloudy",
  "humidity": 65,
  "wind_kph": 12.5,
  "description": "Partly Cloudy"
}
```

## Setup and Installation

### Prerequisites
- Python 3.11+
- pip


### Local Development

1. **Clone the repository**

2**Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3**Set up environment variables**
Copy and paste the data from the env.example into a .enf file and add your api key for the weather api.

4**Run migrations**
   ```bash
   python manage.py migrate
   ```
   
   This creates the database tables needed for the application.

5**Seed initial data (optional but recommended)**
   ```bash
   python manage.py seed_cities
   ```
   
   This will add 10 sample cities to the database.
   To clear existing cities and reseed, use:
   ```bash
   python manage.py seed_cities --clear
   ```

6**Run the development server**
   ```bash
   python manage.py runserver
   ```
   
   You should see output like:
   ```
   Watching for file changes with StatReloader
   Performing system checks...
   System check identified no issues (0 silenced).
   Starting development server at http://127.0.0.1:8000/
   Quit the server with CTRL-BREAK.
   ```

The API will be available at `http://localhost:8000/api/`

## Design Decisions and Assumptions

### Architecture
- **Separation of Concerns**: Weather API integration is separated into a service class (`services.py`) to keep business logic separate from views
- **DRF ViewSets**: Used Django REST Framework ViewSets for clean, RESTful API design
- **Model Design**: City model includes name and optional country field, with unique constraint on name+country combination
- **Error Handling**: Comprehensive error handling for API failures and validation errors

### Simplifications
- **No Authentication**: As per requirements, authentication is not implemented
- **No Caching**: Weather data is fetched fresh on each request (could be improved with caching)
- **No Rate Limiting**: No rate limiting implemented (would be needed in production)

## Testing the API

After running the server, you can test the API endpoints. Here are examples using different methods:

### Quick Test Checklist

1. **Verify the server is running**
   - Open your browser and go to: `http://localhost:8000/api/cities/`
   - You should see a JSON response (empty array `[]` if no cities, or a list if you ran the seeder)

2. **Test with PowerShell (Windows)**
   
   **List all cities:**
   ```powershell
   Invoke-RestMethod -Uri http://localhost:8000/api/cities/ -Method GET
   ```
   
   **Get a specific city:**
   ```powershell
   Invoke-RestMethod -Uri http://localhost:8000/api/cities/1/ -Method GET
   ```
   
   **Add a new city:**
   ```powershell
   $body = @{
       name = "Tokyo"
       country = "Japan"
   } | ConvertTo-Json
   
   Invoke-RestMethod -Uri http://localhost:8000/api/cities/ -Method POST -Body $body -ContentType "application/json"
   ```
   
   **Get weather for a city:**
   ```powershell
   Invoke-RestMethod -Uri "http://localhost:8000/api/cities/1/weather/?date=2025-01-01" -Method GET
   ```
   
   **Get current weather (no date parameter):**
   ```powershell
   Invoke-RestMethod -Uri "http://localhost:8000/api/cities/1/weather/" -Method GET
   ```

3. **Test with curl (if available)**
   
   **List cities:**
   ```bash
   curl http://localhost:8000/api/cities/
   ```
   
   **Add a city:**
   ```bash
   curl -X POST http://localhost:8000/api/cities/ \
     -H "Content-Type: application/json" \
     -d "{\"name\": \"Amsterdam\", \"country\": \"Netherlands\"}"
   ```
   
   **Get weather:**
   ```bash
   curl "http://localhost:8000/api/cities/1/weather/?date=2025-01-01"
   ```

![img_3.png](img_3.png)
![img_2.png](img_2.png)
![img![img_1.png](img_1.png).png](img.png)
