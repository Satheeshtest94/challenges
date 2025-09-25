import streamlit as st

# ------------------ Helper Conversion Functions ------------------ #
def convert_temperature(value, from_unit, to_unit):
    if from_unit == "Celsius":
        if to_unit == "Fahrenheit":
            return (value * 9/5) + 32
        elif to_unit == "Kelvin":
            return value + 273.15
    elif from_unit == "Fahrenheit":
        if to_unit == "Celsius":
            return (value - 32) * 5/9
        elif to_unit == "Kelvin":
            return (value - 32) * 5/9 + 273.15
    elif from_unit == "Kelvin":
        if to_unit == "Celsius":
            return value - 273.15
        elif to_unit == "Fahrenheit":
            return (value - 273.15) * 9/5 + 32
    return value

def convert_length(value, from_unit, to_unit):
    units = {"Meter": 1, "Kilometer": 1000, "Centimeter": 0.01, "Millimeter": 0.001, "Mile": 1609.34, "Yard": 0.9144, "Foot": 0.3048, "Inch": 0.0254}
    return value * units[from_unit] / units[to_unit]

def convert_weight(value, from_unit, to_unit):
    units = {"Kilogram": 1, "Gram": 0.001, "Pound": 0.453592, "Ounce": 0.0283495}
    return value * units[from_unit] / units[to_unit]

def convert_currency(value, from_unit, to_unit):
    # Static rates (for demo). Ideally, fetch live rates via API.
    rates = {"USD": 1, "EUR": 0.93, "INR": 83.0, "JPY": 146.0}
    return value / rates[from_unit] * rates[to_unit]


# ------------------ Streamlit App ------------------ #
st.title("🔄 Unit Converter")

option = st.radio("Choose conversion type:", ["Currency", "Temperature", "Length", "Weight"])

value = st.number_input("Enter value:", value=1.0)

if option == "Currency":
    from_unit = st.selectbox("From", ["USD", "EUR", "INR", "JPY"])
    to_unit = st.selectbox("To", ["USD", "EUR", "INR", "JPY"])
    result = convert_currency(value, from_unit, to_unit)

elif option == "Temperature":
    from_unit = st.selectbox("From", ["Celsius", "Fahrenheit", "Kelvin"])
    to_unit = st.selectbox("To", ["Celsius", "Fahrenheit", "Kelvin"])
    result = convert_temperature(value, from_unit, to_unit)

elif option == "Length":
    from_unit = st.selectbox("From", ["Meter", "Kilometer", "Centimeter", "Millimeter", "Mile", "Yard", "Foot", "Inch"])
    to_unit = st.selectbox("To", ["Meter", "Kilometer", "Centimeter", "Millimeter", "Mile", "Yard", "Foot", "Inch"])
    result = convert_length(value, from_unit, to_unit)

elif option == "Weight":
    from_unit = st.selectbox("From", ["Kilogram", "Gram", "Pound", "Ounce"])
    to_unit = st.selectbox("To", ["Kilogram", "Gram", "Pound", "Ounce"])
    result = convert_weight(value, from_unit, to_unit)

st.success(f"✅ {value} {from_unit} = {result:.4f} {to_unit}")
