"""Spanish DNI / NIE control letter validation."""
import re

__all__ = ["dni_letter", "validate_spanish_id"]

_LETTERS = "TRWAGMYFPDXBNJZSQVHLCKE"


def dni_letter(number):
    """Control letter for an integer or digit string."""
    return _LETTERS[int(number) % 23]


def validate_spanish_id(value):
    s = re.sub(r"[\s-]", "", value).upper()
    m = re.fullmatch(r"(\d{8})([A-Z])", s)
    kind = "DNI"
    if m:
        number, letter = m.group(1), m.group(2)
    else:
        m = re.fullmatch(r"([XYZ])(\d{7})([A-Z])", s)
        if not m:
            return {"valid": False, "type": None, "reason": "expected 8 digits and a letter (DNI) or X/Y/Z, 7 digits and a letter (NIE)"}
        kind = "NIE"
        number, letter = str("XYZ".index(m.group(1))) + m.group(2), m.group(3)
    expected = dni_letter(number)
    if letter != expected:
        return {"valid": False, "type": kind, "expected_letter": expected, "reason": "control letter does not match"}
    return {"valid": True, "type": kind, "expected_letter": expected, "reason": None}
