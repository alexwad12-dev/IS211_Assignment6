
def convert_celsius_to_kelvin(celsius: float) -> float:
    """Takes in a float representing a Celsius measurement, and returns that temperature converted into Kelvins"""
    return celsius + 273.15


def convert_celsius_to_fahrenheit(celsius: float) -> float:
    """Takes in a float representing a Celsius measurement, and returns that temperature converted into Fahrenheit"""
    return (celsius * 9/5) + 32

def convert_fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Takes in a float representing a Fahrenheit measurement, and returns that temperature converted into Celsius"""
    return (fahrenheit - 32) * 5/9

def convert_fahrenheit_to_kelvin(fahrenheit: float) -> float:
    """Takes in a Fahrenheit measurement, and returns that temperature converted into Kelvin"""
    return (fahrenheit - 32) * 5/9 + 273.15

def convert_kelvin_to_celsius(kelvin: float) -> float:
    """Takes in a Kelvin measurement, and returns that temperature converted into Celsius"""
    return kelvin - 273.15

def convert_kelvin_to_fahrenheit(kelvin: float) -> float:
    """Takes in a Kelvin measurement, and returns that temperature converted into Fahrenheit"""
    return (kelvin - 273.15) * 9/5 + 32