# IoT Sensor Management - Bug Reports

## BUG-001: API accepts NaN as minimum measurement value

| Field | Details |
|---|---|
| Bug ID | BUG-001 |
| Related Test Case | TC-009 |
| Module | Sensor Measurements |
| Severity | Medium |
| Priority | Medium |
| Status | Closed |
| Environment | Local development |
| Testing Tool | Postman |
| HTTP Method | GET |
| Endpoint | /api/measurements/?min_value=NaN |

### Description

The measurement filtering API accepts NaN as a
minimum measurement value instead of rejecting it.

### Steps to Reproduce

1. Open Postman.
2. Select the GET method.
3. Enter /api/measurements/?min_value=NaN.
4. Provide a valid authentication token.
5. Send the request.
6. Observe the response status code.

### Expected Result

400 Bad Request, because the minimum value must
be a finite number.

### Actual Result

200 OK.

### Evidence

Postman response showing HTTP 200 OK.

### Resolution
Added validation for non-finite numeric values using math.isfinite().
Corrected queryset return indentation.

### Retesting
- NaN: 400 Bad Request — PASS

### Regression Testing
- Retrieve all measurements — PASS
- Filter by sensor ID — PASS
- Filter by minimum value — PASS

### Final Status
Closed