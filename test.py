import conversions
import conversions_refactored as cr

# ========== First conversions tests ========== #

def test_convert_celsius_to_kelvin():
    print("Testing Celsius to Kelvin...")
    test_cases = [
        (0.0, 273.15),
        (100.0, 373.15),
        (-273.15, 0.0),   # absolute zero
        (300.0, 573.15),
        (25.0, 298.15)
    ]
    for c, expected in test_cases:
        result = conversions.convert_celsius_to_kelvin(c)
        assert round(result, 2) == round(expected, 2), f"Failed: {c}C → {result}K"
        print(f"Passed: {c}C = {result}K")

def test_convert_celsius_to_fahrenheit():
    print("Testing Celsius to Fahrenheit...")
    test_cases = [
        (0.0, 32.0),
        (100.0, 212.0),
        (-40.0, -40.0),   # -40 is the same in both
        (300.0, 572.0),
        (25.0, 77.0)
    ]
    for c, expected in test_cases:
        result = conversions.convert_celsius_to_fahrenheit(c)
        assert round(result, 2) == round(expected, 2), f"Failed: {c}C → {result}F"
        print(f"Passed: {c}C = {result}F")

def test_convert_fahrenheit_to_celsius():
    print("Testing Fahrenheit to Celsius...")
    test_cases = [
        (32.0, 0.0),
        (212.0, 100.0),
        (-40.0, -40.0),
        (77.0, 25.0),
        (572.0, 300.0)
    ]
    for c, expected in test_cases:
        result = conversions.convert_fahrenheit_to_celsius(c)
        assert round(result, 2) == round(expected, 2), f"Failed: {c}C -> {result}K"
        print(f"Passed: {c}C = {result}K")

def test_convert_fahrenheit_to_kelvin():
    print("Testing Fahrenheit to Kelvin...")
    test_cases = [
        (32.0, 273.15),
        (212.0, 373.15),
        (-40.0, 233.15),
        (77.0, 298.15),
        (572.0, 573.15)
    ]
    for c, expected in test_cases:
        result = conversions.convert_fahrenheit_to_kelvin(c)
        assert round(result, 2) == round(expected, 2), f"Failed: {c}F -> {result}K"
        print(f"Passed: {c}F = {result}K")

def test_convert_kelvin_to_celsius():
    print("Testing Kelvin to Celsius...")
    test_cases = [
        (273.15, 0.0),
        (373.15, 100.0),
        (0.0, -273.15),
        (298.15, 25.0),
        (573.15, 300.0)
    ]
    for c, expected in test_cases:
        result = conversions.convert_kelvin_to_celsius(c)
        assert round(result, 2) == round(expected, 2), f"Failed: {c}K -> {result}C"
        print(f"Passed: {c}K = {result}C")

def test_convert_kelvin_to_fahrenheit():
    print("Testing Kelvin to Fahrenheit...")
    test_cases = [
        (273.15, 32.0),
        (373.15, 212.0),
        (0.0, -459.67),  # absolute zero
        (298.15, 77.0),
        (573.15, 572.0)
    ]
    for c, expected in test_cases:
        result = conversions.convert_kelvin_to_fahrenheit(c)
        assert round(result, 2) == round(expected, 2), f"Failed: {c}K -> {result}F"
        print(f"Passed: {c}K = {result}F")


# ========== Refactored conversions tests ========== #

def test_refactored():
    print("Testing refactored conversions...")

    # Temperature
    assert round(cr.convert("Celsius", "Fahrenheit", 0.0), 2) == 32.0
    assert round(cr.convert("Fahrenheit", "Celsius", 212.0), 2) == 100.0
    assert round(cr.convert("Kelvin", "Celsius", 0.0), 2) == -273.15
    assert round(cr.convert("Celsius", "Kelvin", -273.15), 2) == 0.0

    # Distance
    assert round(cr.convert("Miles", "Yards", 1), 2) == 1760.00
    assert round(cr.convert("Yards", "Meters", 1), 4) == 0.9144

    # Identity conversion
    assert cr.convert("Celsius", "Celsius", 50) == 50

    # Exception
    try:
        cr.convert("Celsius", "Meters", 1)
    except cr.ConversionNotPossible:
        print("Passed exception test!")
