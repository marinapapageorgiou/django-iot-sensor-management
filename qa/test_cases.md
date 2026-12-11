# IoT Sensor Management — Manual Test Cases

## TC-001: Device Name Validation

| Field | Details |
|---|---|
| Test Case ID | TC-001 |
| Module | Devices |
| Test Type | Functional / Negative Testing |
| Priority | High |
| Preconditions | Running server and valid authentication token |
| HTTP Method | POST |
| Endpoint | /api/devices/ |
| Test Data | name: AB, location: Athens |
| Expected Result | 400 Bad Request |
| Actual Result | 400 Bad Request - Name validation error |
| Status | PASS |

### Test Steps

1. Open Postman.
2. Select the POST method.
3. Enter the endpoint URL.
4. Provide a valid authentication token.
5. Enter a device name shorter than 3 characters.
6. Send the request.
7. Verify the response status code and error message.

## Device Name - Boundary Value Testing

| ID | Input | Length | Expected Status | Actual Status | Result |
|---|---|---|---|---|---|
| TC-001 | AB | 2 | 400 | 400 | PASS |
| TC-002 | ABC | 3 | 201 | 201 | PASS |
| TC-003 | ABCD | 4 | 201 | 201 | PASS |

## Authentication Testing

| ID | Scenario | Expected Status | Actual Status | Result |
|---|---|---|---|---|
| TC-004 | Valid token | 200 | 200 | PASS |
| TC-005 | Missing token | 401 | 401 | PASS |
| TC-006 | Invalid token | 401 | 401 | PASS |

## Measurement Filtering - Edge Case Testing

| ID | Input | Expected Status | Actual Status | Result |
|---|---|---|---|---|
| TC-007 | 25 | 200 | PASS | PASS |
| TC-008 | abc | 400 | PASS | PASS |
| TC-009 | NaN | 400 | 200 | FAIL |
| TC-010 | Infinity | 400 | 400 | PASS |