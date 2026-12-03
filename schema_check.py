MISSING_TOKENS = {"", "NA", "null", "None"}

SCHEMA = {
    "subscriber_id": {"type": "str", "required": True},
    "plan_id": {"type": "str", "required": True, "allowed": ["P01", "P02", "P03", "P04", "P05", "P06", "P07", "P08"]},
    "contract": {"type": "str", "required": True, "allowed": ["month-to-month", "one-year", "two-year"]},
    "tenure_months": {"type": "int", "required": True, "min": 1, "max": 72},
    "monthly_charges_inr": {"type": "float", "required": True, "min": 1, "max": 3000},
    "support_calls_30d": {"type": "int", "required": True, "min": 0, "max": 20},
    "autopay": {"type": "str", "required": True, "allowed": ["Yes", "No"]},
}

def safe_int(value):
    if isinstance(value, bool) or value is None:
        return None
    try:
        return int(value)
    except (ValueError, TypeError):
        return None
def safe_float(value):
    if isinstance(value, bool) or value is None:
        return None
    try:
        return float(value)
    except (ValueError, TypeError):
        return None

def validate_record(record, schema=SCHEMA):
    violations = []
    for field, rules in schema.items():
        raw_val = record.get(field)

        is_missing = raw_val is None or str(raw_val).strip() in MISSING_TOKENS
        if is_missing:
            if rules.get("required"):
                violations.append((field, "required"))
            continue
        expected_type = rules["type"]
        if expected_type == "int":
            val = safe_int(raw_val)
            if val is None:
                violations.append((field, "type"))
                continue
        elif expected_type == "float":
            val = safe_float(raw_val)
            if val is None:
                violations.append((field, "type"))
                continue
        else:
            val = str(raw_val)

        if "min" in rules and val < rules["min"]:
            violations.append((field, "min"))
        if "max" in rules and val > rules["max"]:
            violations.append((field, "max"))
        if "allowed" in rules and val not in rules["allowed"]:
            violations.append((field, "allowed"))
    return violations