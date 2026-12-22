"""Pure conversion functions for length, weight, temperature, and currency."""

LENGTH_TO_METERS: dict[str, float] = {
    "m": 1.0,
    "km": 1000.0,
    "cm": 0.01,
    "mm": 0.001,
    "mi": 1609.344,
    "ft": 0.3048,
    "in": 0.0254,
}

WEIGHT_TO_KG: dict[str, float] = {
    "kg": 1.0,
    "g": 0.001,
    "lb": 0.45359237,
    "oz": 0.02834952,
}


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a length value using metres as the base unit."""
    src = from_unit.strip().lower()
    dst = to_unit.strip().lower()
    if src not in LENGTH_TO_METERS or dst not in LENGTH_TO_METERS:
        raise ValueError(f"Unsupported length unit: {from_unit!r} or {to_unit!r}")
    if value < 0:
        raise ValueError("Length cannot be negative.")
    meters = value * LENGTH_TO_METERS[src]
    return meters / LENGTH_TO_METERS[dst]


def convert_weight(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a weight value using kilograms as the base unit."""
    src = from_unit.strip().lower()
    dst = to_unit.strip().lower()
    if src not in WEIGHT_TO_KG or dst not in WEIGHT_TO_KG:
        raise ValueError(f"Unsupported weight unit: {from_unit!r} or {to_unit!r}")
    if value < 0:
        raise ValueError("Weight cannot be negative.")
    kg = value * WEIGHT_TO_KG[src]
    return kg / WEIGHT_TO_KG[dst]


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature between Celsius (C), Fahrenheit (F), and Kelvin (K)."""
    src = from_unit.strip().upper()
    dst = to_unit.strip().upper()
    valid = {"C", "F", "K"}
    if src not in valid or dst not in valid:
        raise ValueError(f"Unsupported temperature unit: {from_unit!r} or {to_unit!r}")

    # Convert to Celsius first
    if src == "C":
        celsius = value
    elif src == "F":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if celsius < -273.15:
        raise ValueError("Temperature cannot be below absolute zero (-273.15 C).")

    # Convert from Celsius to target
    if dst == "C":
        return celsius
    if dst == "F":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def convert_currency(
    amount: float, from_code: str, to_code: str, rates: dict[str, float]
) -> float:
    """Convert currency using a dictionary of exchange rates relative to base."""
    src = from_code.strip().upper()
    dst = to_code.strip().upper()
    if src not in rates or dst not in rates:
        raise ValueError(f"Unsupported currency code: {from_code!r} or {to_code!r}")
    if amount < 0:
        raise ValueError("Currency amount cannot be negative.")
    in_base = amount / rates[src]
    return in_base * rates[dst]


if __name__ == "__main__":
    print(f"1 km -> m: {convert_length(1, 'km', 'm')}")
    print(f"0 C -> F: {convert_temperature(0, 'C', 'F')}")
