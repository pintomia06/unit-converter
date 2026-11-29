# Unit Converter

A graphical unit converter built with Python and Tkinter. It supports multiple measurement categories, displays conversion formulas, and keeps a history of previous conversions.

## Preview

### Main Interface
![Unit Converter](images/unit-converter.png)

### Category Selection
![Category Selection](images/choices.png)

### Conversion
![Conversion](images/conversion.png)

### Formula and History
![Formula and History](images/formula-history.png)

## Features

- **Multiple categories:** Convert between units across 11 measurement categories.
- **Temperature conversion:** Supports Celsius, Fahrenheit, and Kelvin.
- **Conversion formulas:** Displays the formula or conversion factor used for each calculation.
- **Conversion history:** Automatically saves previous conversions.
- **Persistent storage:** Keeps conversion history between application sessions using JSON.
- **Swap units:** Quickly switch the source and target units.
- **Copy results:** Copy conversion results to the clipboard.
- **Custom themes:** Includes customizable color palettes.
- **Scrollable interface:** Navigate the application using the mouse wheel or scroll controls.
- **Input validation:** Handles empty and invalid numeric input.

## Supported Categories

- Length
- Mass
- Volume
- Energy
- Pressure
- Speed
- Frequency
- Data Storage
- Area
- Time
- Temperature

## Requirements

- Python 3.10+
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

## How to Use

1. Select a measurement category.
2. Choose the source unit in the **From** field.
3. Choose the target unit in the **To** field.
4. Enter the value you want to convert.
5. Click **CONVERT** or press Enter.
6. View the converted result and its formula.

Additional options:

- **SWAP:** Exchange the source and target units.
- **COPY:** Copy the conversion result.
- **CLEAR:** Clear the current conversion.
- **Clear History:** Delete the saved conversion history.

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
├── README.md
├── .gitignore
└── images/
    ├── choices.png
    ├── conversion.png
    ├── unit-converter.png
    └── formula-history.png
```

## Technologies

- Python
- Tkinter
- JSON

## Future Improvements

- Add more measurement categories.
