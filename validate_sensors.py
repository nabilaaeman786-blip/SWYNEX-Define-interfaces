import csv

ALLOWED_SENSORS = {"voltage": "V", "current": "A", "temperature": "°C"}
ALLOWED_STATUSES = {"open", "pending", "closed"}
REQUIRED_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]


def validate_record(row):
    errors = []

    # 1. Check required/missing fields
    for field in REQUIRED_FIELDS:
        if field not in row or str(row[field]).strip() == "":
            errors.append(f"Missing or empty field: {field}")

    if errors:
        return False, "; ".join(errors)

    # 2. Check sensor enum
    sensor = row["sensor"].strip().lower()
    if sensor not in ALLOWED_SENSORS:
        errors.append(f"Invalid sensor type: '{sensor}'")

    # 3. Check numeric value & threshold
    try:
        value = float(row["value"])
        threshold = float(row["threshold"])
    except ValueError:
        errors.append("Non-numeric value or threshold")
        return False, "; ".join(errors)

    # 4. Check status enum
    status = row["status"].strip().lower()
    if status not in ALLOWED_STATUSES:
        errors.append(f"Invalid status: '{status}'")

    # 5. Check threshold constraint
    if value > threshold:
        unit = ALLOWED_SENSORS.get(sensor, "")
        errors.append(
            f"Threshold exceeded: value ({value}{unit}) > threshold ({threshold}{unit})"
        )

    if errors:
        return False, "; ".join(errors)
    return True, "PASS"


def main():
    test_cases = [
        {
            "name": "TC-01: Normal case (within threshold)",
            "row": {
                "sample_id": "SAMPLE-0001",
                "timestamp": "2026-01-01",
                "sensor": "voltage",
                "value": "42",
                "threshold": "60",
                "status": "open",
            },
        },
        {
            "name": "TC-02: Empty/missing input case",
            "row": {
                "sample_id": "SAMPLE-0002",
                "timestamp": "2026-01-01",
                "sensor": "current",
                "value": "",
                "threshold": "57",
                "status": "open",
            },
        },
        {
            "name": "TC-03: Constraint-violation case (value > threshold)",
            "row": {
                "sample_id": "SAMPLE-0003",
                "timestamp": "2026-01-01",
                "sensor": "temperature",
                "value": "71",
                "threshold": "56",
                "status": "pending",
            },
        },
    ]

    print("=== VALIDATION TEST CASES ===")
    for tc in test_cases:
        passed, message = validate_record(tc["row"])
        print(f"{tc['name']} -> {'PASS' if passed else 'FLAGGED/FAIL'} | {message}")

    # Validate full CSV if present
    try:
        with open("practice-data.csv", mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            print("\n=== FULL DATASET CHECK (practice-data.csv) ===")
            total = 0
            flagged = 0
            for row in reader:
                total += 1
                passed, message = validate_record(row)
                if not passed:
                    flagged += 1
            print(f"Total records checked: {total} | Within threshold: {total - flagged} | Flagged: {flagged}")
    except FileNotFoundError:
        print("\n(Place practice-data.csv in this folder to run the full dataset check.)")


if __name__ == "__main__":
    main()
