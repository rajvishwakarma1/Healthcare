# Doctor Management API Documentation

This document describes the Doctor Management API endpoints for the Healthcare Backend system.

## Authentication

All Doctor API endpoints require JWT authentication. Include the access token in the Authorization header:

```
Authorization: Bearer <access_token>
```

## Base URL

All doctor endpoints are prefixed with `/api/doctors/`

## Global Access

**Important**: Unlike patient records, doctor records are accessible to all authenticated users. Any authenticated user can view, create, update, and delete doctor records.

## Endpoints

### 1. List Doctors

**GET** `/api/doctors/`

Retrieve a list of all doctors in the system.

#### Query Parameters

| Parameter | Type | Description | Example |
|-----------|------|-------------|----------|
| `specialization` | string | Filter by specialization | `?specialization=CARDIOLOGY` |
| `experience` | integer | Filter by exact experience | `?experience=10` |
| `search` | string | Search in name, contact, email, license_number, specialization | `?search=John` |
| `ordering` | string | Order by field (name, specialization, experience, created_at) | `?ordering=-experience` |
| `page` | integer | Page number for pagination | `?page=2` |

#### Response

```json
{
  "count": 50,
  "next": "http://localhost:8000/api/doctors/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Dr. John Smith",
      "specialization": "CARDIOLOGY",
      "specialization_display": "Cardiology",
      "contact": "+1234567890",
      "experience": 10,
      "experience_display": "10 years",
      "email": "dr.smith@hospital.com",
      "created_at": "2024-01-15"
    }
  ],
  "metadata": {
    "total_doctors": 50,
    "user": "admin_user"
  }
}
```

### 2. Create Doctor

**POST** `/api/doctors/`

Create a new doctor record.

#### Request Body

```json
{
  "name": "Dr. John Smith",
  "specialization": "CARDIOLOGY",
  "contact": "+1234567890",
  "experience": 10,
  "email": "dr.smith@hospital.com",
  "license_number": "MD123456"
}
```

#### Required Fields

- `name` (string): Doctor's full name
- `specialization` (string): Medical specialization (see choices below)
- `contact` (string): Contact number (must be unique)
- `experience` (integer): Years of experience (0-60)

#### Optional Fields

- `email` (string): Email address
- `license_number` (string): Medical license number

#### Specialization Choices

- `CARDIOLOGY` - Cardiology
- `DERMATOLOGY` - Dermatology
- `ENDOCRINOLOGY` - Endocrinology
- `GASTROENTEROLOGY` - Gastroenterology
- `GENERAL_MEDICINE` - General Medicine
- `GYNECOLOGY` - Gynecology
- `NEUROLOGY` - Neurology
- `ONCOLOGY` - Oncology
- `ORTHOPEDICS` - Orthopedics
- `PEDIATRICS` - Pediatrics
- `PSYCHIATRY` - Psychiatry
- `RADIOLOGY` - Radiology
- `SURGERY` - Surgery
- `UROLOGY` - Urology
- `OTHER` - Other

#### Response

```json
{
  "message": "Doctor created successfully",
  "doctor": {
    "id": 1,
    "name": "Dr. John Smith",
    "specialization": "CARDIOLOGY",
    "specialization_display": "Cardiology",
    "contact": "+1234567890",
    "experience": 10,
    "experience_display": "10 years",
    "email": "dr.smith@hospital.com",
    "license_number": "MD123456",
    "created_at": "2024-01-15 10:30:00",
    "updated_at": "2024-01-15 10:30:00"
  }
}
```

### 3. Retrieve Doctor

**GET** `/api/doctors/{id}/`

Retrieve details of a specific doctor.

#### Response

```json
{
  "doctor": {
    "id": 1,
    "name": "Dr. John Smith",
    "specialization": "CARDIOLOGY",
    "specialization_display": "Cardiology",
    "contact": "+1234567890",
    "experience": 10,
    "experience_display": "10 years",
    "email": "dr.smith@hospital.com",
    "license_number": "MD123456",
    "created_at": "2024-01-15 10:30:00",
    "updated_at": "2024-01-15 10:30:00"
  }
}
```

### 4. Update Doctor (Full)

**PUT** `/api/doctors/{id}/`

Update all fields of a doctor record.

#### Request Body

```json
{
  "name": "Dr. John Updated",
  "specialization": "CARDIOLOGY",
  "contact": "+1234567890",
  "experience": 12,
  "email": "dr.updated@hospital.com",
  "license_number": "MD123456"
}
```

#### Response

```json
{
  "message": "Doctor updated successfully",
  "doctor": {
    "id": 1,
    "name": "Dr. John Updated",
    "specialization": "CARDIOLOGY",
    "specialization_display": "Cardiology",
    "contact": "+1234567890",
    "experience": 12,
    "experience_display": "12 years",
    "email": "dr.updated@hospital.com",
    "license_number": "MD123456",
    "created_at": "2024-01-15 10:30:00",
    "updated_at": "2024-01-15 11:45:00"
  }
}
```

### 5. Update Doctor (Partial)

**PATCH** `/api/doctors/{id}/`

Update specific fields of a doctor record.

#### Request Body

```json
{
  "experience": 15
}
```

#### Response

Same as full update response with only the specified fields changed.

### 6. Delete Doctor

**DELETE** `/api/doctors/{id}/`

Delete a doctor record.

#### Response

```json
{
  "message": "Doctor \"Dr. John Smith\" deleted successfully"
}
```

### 7. Doctor Statistics

**GET** `/api/doctors/statistics/`

Get statistical information about all doctors in the system.

#### Response

```json
{
  "total_doctors": 50,
  "specialization_distribution": {
    "cardiology": {
      "count": 8,
      "display_name": "Cardiology"
    },
    "general_medicine": {
      "count": 12,
      "display_name": "General Medicine"
    },
    "surgery": {
      "count": 6,
      "display_name": "Surgery"
    }
  },
  "experience_distribution": {
    "junior": 15,
    "mid_level": 20,
    "senior": 15
  },
  "average_experience": 12.5,
  "user": "admin_user"
}
```

### 8. Advanced Search

**GET** `/api/doctors/search/?q={query}`

Search doctors by name, contact, email, license number, or specialization.

#### Query Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `q` | string | Yes | Search query |

#### Response

```json
{
  "query": "cardiology",
  "results_count": 8,
  "doctors": [
    {
      "id": 1,
      "name": "Dr. John Smith",
      "specialization": "CARDIOLOGY",
      "specialization_display": "Cardiology",
      "contact": "+1234567890",
      "experience": 10,
      "experience_display": "10 years",
      "email": "dr.smith@hospital.com",
      "created_at": "2024-01-15"
    }
  ]
}
```

### 9. Doctors by Specialization

**GET** `/api/doctors/by_specialization/?specialization={specialization}`

Get all doctors of a specific specialization.

#### Query Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `specialization` | string | Yes | Specialization code (e.g., CARDIOLOGY) |

#### Response

```json
{
  "specialization": "CARDIOLOGY",
  "specialization_display": "Cardiology",
  "doctors_count": 8,
  "doctors": [
    {
      "id": 1,
      "name": "Dr. John Smith",
      "specialization": "CARDIOLOGY",
      "specialization_display": "Cardiology",
      "contact": "+1234567890",
      "experience": 10,
      "experience_display": "10 years",
      "email": "dr.smith@hospital.com",
      "created_at": "2024-01-15"
    }
  ]
}
```

## Error Responses

### 400 Bad Request

```json
{
  "field_name": [
    "Error message describing the validation issue"
  ]
}
```

### 401 Unauthorized

```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 404 Not Found

```json
{
  "detail": "Not found."
}
```

### 403 Forbidden

```json
{
  "detail": "You do not have permission to perform this action."
}
```

## Validation Rules

### Name
- Required
- Minimum 2 characters
- Automatically formatted to title case

### Specialization
- Required
- Must be one of the predefined choices

### Contact
- Required
- Must be unique across all doctors
- Must contain at least 10 digits
- Can include spaces, +, -, (, ) characters

### Experience
- Required
- Integer between 0 and 60 years

### Email
- Optional
- Must be valid email format if provided

### License Number
- Optional
- Text field for any license number format

## Usage Examples

### Using cURL

```bash
# Get access token first
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "your_username", "password": "your_password"}'

# Create a doctor
curl -X POST http://localhost:8000/api/doctors/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "name": "Dr. John Smith",
    "specialization": "CARDIOLOGY",
    "contact": "+1234567890",
    "experience": 10,
    "email": "dr.smith@hospital.com",
    "license_number": "MD123456"
  }'

# List all doctors
curl -X GET http://localhost:8000/api/doctors/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Get doctors by specialization
curl -X GET "http://localhost:8000/api/doctors/by_specialization/?specialization=CARDIOLOGY" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Get doctor statistics
curl -X GET http://localhost:8000/api/doctors/statistics/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Using JavaScript (Fetch API)

```javascript
// Assuming you have the access token stored
const accessToken = 'your_access_token_here';

// Create a doctor
fetch('/api/doctors/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${accessToken}`
  },
  body: JSON.stringify({
    name: 'Dr. John Smith',
    specialization: 'CARDIOLOGY',
    contact: '+1234567890',
    experience: 10,
    email: 'dr.smith@hospital.com',
    license_number: 'MD123456'
  })
})
.then(response => response.json())
.then(data => console.log(data));

// List doctors with filtering
fetch('/api/doctors/?specialization=CARDIOLOGY&ordering=-experience', {
  headers: {
    'Authorization': `Bearer ${accessToken}`
  }
})
.then(response => response.json())
.then(data => console.log(data));

// Search doctors
fetch('/api/doctors/search/?q=cardiology', {
  headers: {
    'Authorization': `Bearer ${accessToken}`
  }
})
.then(response => response.json())
.then(data => console.log(data));
```

## Best Practices

1. **Always include authentication headers** in your requests
2. **Handle pagination** when listing doctors if you have many records
3. **Use appropriate HTTP methods** for different operations
4. **Validate data on the client side** before sending requests
5. **Handle error responses** gracefully in your application
6. **Use filtering and search** to improve user experience
7. **Store JWT tokens securely** and refresh them when needed
8. **Ensure contact uniqueness** when creating or updating doctors

## Rate Limiting

Currently, there are no rate limits implemented, but it's recommended to implement reasonable request limits in production.

## Pagination

The API uses page-based pagination with a default page size of 20 doctors per page. Use the `page` parameter to navigate through pages.

## Global Access vs Patient Isolation

Unlike the Patient API where each user can only see their own patients, the Doctor API provides global access:

- **All authenticated users can see all doctors**
- **Any authenticated user can create, update, or delete any doctor**
- **No user isolation or ownership concept for doctors**
- **Doctors are shared resources across the entire system**

This design allows for a centralized doctor database that all users can access and manage collaboratively.
