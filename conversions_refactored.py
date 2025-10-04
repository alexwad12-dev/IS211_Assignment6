class ConversionNotPossible(Exception):
    pass

def convert(fromUnit: str, toUnit: str, value: float) -> float:
    fromUnit = fromUnit.lower()
    toUnit = toUnit.lower()

    # Temperature conversions
    if fromUnit in ["celsius", "fahrenheit", "kelvin"] and toUnit in ["celsius", "fahrenheit", "kelvin"]:
        # Step 1: Convert everything to Celsius first
        if fromUnit == "celsius":
            c = value
        elif fromUnit == "fahrenheit":
            c = (value - 32) * 5/9
        elif fromUnit == "kelvin":
            c = value - 273.15

        # Step 2: Convert Celsius to target unit
        if toUnit == "celsius":
            return c
        elif toUnit == "fahrenheit":
            return (c * 9/5) + 32
        elif toUnit == "kelvin":
            return c + 273.15

    # Distance conversions
    elif fromUnit in ["meters", "yards", "miles"] and toUnit in ["meters", "yards", "miles"]:
        # Step 1: Convert to meters
        if fromUnit == "meters":
            m = value
        elif fromUnit == "yards":
            m = value * 0.9144
        elif fromUnit == "miles":
            m = value * 1609.34

        # Step 2: Convert meters to target unit
        if toUnit == "meters":
            return m
        elif toUnit == "yards":
            return m / 0.9144
        elif toUnit == "miles":
            return m / 1609.34

    # Same unit → same value
    elif fromUnit == toUnit:
        return value

    # If none of the above, raise exception
    else:
        raise ConversionNotPossible(f"Cannot convert from {fromUnit} to {toUnit}")
