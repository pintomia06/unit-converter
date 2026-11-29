
def convert(value, from_unit, to_unit, table):

    base = value * table[from_unit]

    result = base / table[to_unit]

    return result

def convert_temp(value, from_unit, to_unit):
    if from_unit == to_unit:
        return value

    if from_unit == "Celsius":
        if to_unit == "Fahrenheit":
            result = value * 9/5 + 32
        elif to_unit == "Kelvin":
            result = value + 273.15

    elif from_unit == "Fahrenheit":
        if to_unit == "Celsius":
            result = (value - 32) * 5/9
        elif to_unit == "Kelvin":
            result = (value - 32) * 5/9 + 273.15

    elif from_unit == "Kelvin":
        if to_unit == "Celsius":
            result = value - 273.15
        elif to_unit == "Fahrenheit":
            result = (value - 273.15) * 9/5 + 32

    return round(result, 2)
    
