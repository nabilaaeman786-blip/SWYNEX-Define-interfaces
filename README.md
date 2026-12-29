# SWYNEX-Define-interfaces

**Embedded Systems Internship — Task 1: Define interfaces**  
**Project:** Sensor Monitor (Simulated)

## 1. Overview
This repository defines the data interface specification, field formats, measurement units, and validation workflow for a simulated embedded sensor monitor. Using the supplied synthetic dataset (`practice-data.csv`, 24 records across 6 fields), the project demonstrates how incoming sensor readings are verified without silently altering missing or invalid inputs.

## 2. Repository Contents
| File | Description |
| :--- | :--- |
| `interface-spec.md` | Full interface specification covering fields, data types, assumed units, and validation rules |
| `practice-data.csv` | Original unchanged synthetic input dataset (24 records, 6 fields) |
| `validate_sensors.py` | Python script that runs the three validation test cases and checks the full dataset |
| `validation-template.csv` | Recorded validation evidence (Expected vs. Observed results) |
| `README.md` | Project overview, assumptions, setup, and limitations |

## 3. Virtual Sensor Interface & Units
Because `practice-data.csv` stores raw numerical values without unit suffixes, the following units and polling interval are documented as explicit assumptions:

| Sensor | Assumed Unit | Assumed Polling Interval | Allowed Status Values |
| :--- | :--- | :--- | :--- |
| `voltage` | Volts (`V`) | 1 second (simulated) | `open`, `pending`, `closed` |
| `current` | Amperes (`A`) | 1 second (simulated) | `open`, `pending`, `closed` |
| `temperature` | Degrees Celsius (`°C`) | 1 second (simulated) | `open`, `pending`, `closed` |

**Core Input Fields:** `sample_id`, `timestamp`, `sensor`, `value`, `threshold`, `status`

## 4. Assumptions & Decisions
- **Original data preserved:** `practice-data.csv` is kept untouched; validation runs read-only against it.
- **No silent imputation:** Missing or empty fields are flagged and rejected rather than automatically filled in.
- **Explicit units:** `V`, `A`, and `°C` are assigned consistently to `voltage`, `current`, and `temperature`.
- **Threshold rule:** Any reading where `value > threshold` is flagged as exceeding the documented constraint.
- **Local/sandbox execution:** Only synthetic supplied data is used; no credentials, real accounts, or hardware connections are required.

## 5. How to Run
Make sure Python 3 is installed, then run the validation script from the repository folder:

```bash
python validate_sensors.py
