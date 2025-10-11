
import streamlit as st

#Title of the app
st.title("Unit Converter App")

# Side bar Menu for Unit types
option = st.sidebar.selectbox(
    "Select Unit Type",
    ("Length","Weight","Temperature")
)
#------ LENGTH CONVERTER -------
if option == "Length":
    st.header("Length Converter")
    units = ["Meters","Kilometers", "Miles"]
    from_unit = st.selectbox("From",units)
    to_unit = st.selectbox("To",units)
    value = st.number_input("Enter value:",min_value=0.0,step = 0.1)

    # Conversion Logic
    if st.button("Convert"):
        result = 0
        #convert input to meters
        if from_unit == "Meters":
            meters = value
        elif from_unit == "Kilometers":
            meters = value * 1000
        elif from_unit == "Miles":
            meters = value * 1609.34

            #convert meters to output unit
        if to_unit == "Meters":
            result = meters
        elif to_unit == "Kilometers":
            result = meters / 1000
        elif to_unit == "Miles":
            result = meters / 1609.34

        st.success(f"{value} {from_unit} = {result:.4f} {to_unit}")
    
#--------WEIGHT CONVERTER --------
elif option == "Weight":
    st.header("Weight Converter")
    units = ["Grams","Kilograms","Pounds"]
    from_unit = st.selectbox("From",units)
    to_unit = st.selectbox("To",units)
    value = st.number_input("Enter value:",min_value=0.0 , step = 0.1)
     
    if st.button("Convert"):
        result = 0
        #convert input to grams 
        if from_unit == "Grams":
            grams = value
        elif from_unit == "Kilograms":
            grams =  value * 1000
        elif from_unit == "Pounds":
            grams = value*453.592

        #convert grams to output unit
        if to_unit == "Grams":
            result = grams
        elif to_unit == "Kilograms":
            result = grams / 1000
        elif to_unit == "Pounds":
            result = grams / 453.592

        st.success(f"{value} {from_unit} = {result:.4f} {to_unit}")


#--------TEMEPERATURE CONVERTER----------
elif option == "Temperature":
    st.header("Temperature Converter")
    units = ["Celsius","Fahrenheit","Kelvin"]
    from_unit = st.selectbox("From",units)
    to_unit = st.selectbox("To",units)
    value = st.number_input("Enter Temperature value:" , step = 0.1)

    if st.button("Convert"):
        result = 0

        #Convert to celsius first
        if from_unit == "Celsius":
            celcius = value
        elif from_unit == "Fahrenheit":
            celcius = (value - 32) * 5/9
        elif from_unit == "Kelvin":
            celcius = value-273.15

        # convert from Celsius to target unit
        if to_unit == "Celsius":
            result = celcius
        elif to_unit == "Fahrenheit":
            result = (celcius * 9/5) + 32
        elif to_unit == "Kelvin":
            result = celcius + 273.15

        st.success(f"{value} {from_unit} = {result:.2f} {to_unit}")        