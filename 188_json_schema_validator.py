"""
Project 188: Lightweight JSON Schema Validator
Concepts: dictionary schema matching, type validation, range assertions.
"""
def validate_user_schema(data):
    errors = []
    required = {"username": str, "email": str, "age": int}
    for field, expected_type in required.items():
        if field not in data:
            errors.append(f"Missing required field: '{field}'")
        elif not isinstance(data[field], expected_type):
            errors.append(f"Field '{field}' should be {expected_type.__name__}, got {type(data[field]).__name__}")
    
    if "age" in data and isinstance(data["age"], int) and not (0 <= data["age"] <= 120):
        errors.append("Field 'age' must be between 0 and 120")

    return errors

def main():
    print("=== JSON SCHEMA VALIDATOR ===")
    test_record = {"username": "codemaster", "email": "dev@test.org", "age": 28}
    errs = validate_user_schema(test_record)
    if not errs:
        print(f"Record {test_record} is VALID [OK]")
    else:
        print("Validation errors:", errs)

if __name__ == "__main__":
    main()
