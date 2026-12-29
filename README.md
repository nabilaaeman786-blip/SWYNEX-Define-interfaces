# SWYNEX-Define-interfaces
# Virtual Sensor Monitor — Interface Specification

## 1. Overview
This specification defines the data interface, field formats, measurement units, and validation constraints for the simulated embedded sensor monitor (`practice-data.csv`, 24 records, 6 fields).

## 2. Field Definitions
| Field Name | Data Type | Format / Allowed Values | Nullable | Description |
| :--- | :--- | :--- | :--- | :--- |
| `sample_id` | String | `SAMPLE-XXXX` (e.g., `SAMPLE-0001`) | No | Unique identifier for each sensor reading |
| `timestamp` | DateTime | ISO 8601 (`YYYY-MM-DDTHH:MM:SS` or `YYYY-MM-DD`) | No | Time when the reading was recorded |
| `sensor` | String (Enum) | `voltage`, `current`, `temperature` | No | Virtual sensor channel identifier |
| `value` | Float / Int | Numeric (unit depends on `sensor`) | No | Measured sensor value |
| `threshold` | Float / Int | Numeric (same unit as `value`) | No | Configured alert/comparison threshold for the sample |
| `status` | String (Enum) | `open`, `pending`, `closed` | No | Ticket/event workflow status for the reading |

## 3. Virtual Sensor Units & Assumptions
Because `practice-data.csv` stores raw numbers without unit suffixes, the following units and polling assumptions are documented:

| Sensor Type | Unit | Assumed Polling Interval | Example Value |
| :--- | :--- | :--- | :--- |
| `voltage` | Volts (`V`) | 1 second (simulated) | `42` V (threshold: `60` V) |
| `current` | Amperes (`A`) | 1 second (simulated) | `14` A (threshold: `57` A) |
| `temperature` | Degrees Celsius (`°C`) | 1 second (simulated) | `71` °C (threshold: `56` °C) |

## 4. Validation Rules & Constraints
1. **Required Fields:** All 6 columns (`sample_id`, `timestamp`, `sensor`, `value`, `threshold`, `status`) must be present and non-empty. Missing values must **not** be silently replaced.
2. **Valid Sensor Type:** `sensor` must be one of `voltage`, `current`, or `temperature`.
3. **Numeric Integrity:** `value` and `threshold` must be valid numeric values.
4. **Threshold Check:** When `value > threshold`, the reading exceeds the documented threshold constraint and should be flagged for review.
5. **Valid Status:** `status` must be one of `open`, `pending`, or `closed`.
