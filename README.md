# Unit Converter

A graphical unit converter built with Python and Tkinter. It supports multiple measurement categories, displays conversion formulas, and keeps a history of previous conversions.

## Preview

![Unit Converter](images/unit-converter.png)

![Conversion Categories](images/choices.png)

![Conversion Example](images/conversion.png)

![Formula and History](images/formula-history.png)

## Features

- Convert between units across 11 different categories.
- Support for length, mass, volume, energy, pressure, speed, frequency, data storage, area, time, and temperature.
- Dedicated conversion formulas for Celsius, Fahrenheit, and Kelvin.
- Display the formula used for each conversion.
- Save and display conversion history.
- Keep up to 30 previous conversions.
- Swap the source and target units.
- Copy conversion results to the clipboard.
- Clear input fields and conversion history.
- Scrollable interface.
- Customizable color themes.

## Requirements

- Python 3.10 or later
- Tkinter (included with most standard Python installations)

No external Python libraries are required.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/pintomia06/python-unit-converter.git
   ```

2. Navigate to the project folder:

   ```bash
   cd python-unit-converter
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## Supported Categories

| Category | Examples |
|---|---|
| Length | Meters, Kilometers, Miles, Feet |
| Mass | Grams, Kilograms, Pounds, Ounces |
| Volume | Liters, Milliliters, Gallons, Pints |
| Energy | Joules, Calories, Kilowatt-hours |
| Pressure | Pascal, Bar, PSI, Atmosphere |
| Speed | Meter/Second, Kilometer/Hour, Mile/Hour |
| Frequency | Hertz, Kilohertz, Megahertz |
| Data Storage | Bits, Bytes, KB, MB, GB, TB |
| Area | Square Meters, Square Feet, Acres, Hectares |
| Time | Seconds, Minutes, Hours, Days |
| Temperature | Celsius, Fahrenheit, Kelvin |

## Project Structure

```text
python-unit-converter/
├── main.py
├── gui.py
├── converter.py
├── units.py
├── history.py
├── history.json
├── themes.py
├── images/
└── README.md
```

## Technologies

- Python
- Tkinter
- JSON

## Future Improvements

- Add more measurement categories and units.
