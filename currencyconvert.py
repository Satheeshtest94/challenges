import streamlit as st

# --- Static conversion rates (1 unit of key = value in INR)
conversion_rates = {
    "INR": 1.0,
    "USD": 83.0,   # 1 USD = 83 INR
    "EUR": 90.0,   # 1 EUR = 90 INR
    "GBP": 105.0,  # 1 GBP = 105 INR
    "JPY": 0.56    # 1 JPY = 0.56 INR
}

st.title("💱 Currency Converter")

# User input
amount = st.number_input("Enter amount:", min_value=0.0, step=1.0)
from_currency = st.selectbox("From:", list(conversion_rates.keys()))
to_currency = st.selectbox("To:", list(conversion_rates.keys()))

if st.button("Convert"):
    # Convert input to INR first
    amount_in_inr = amount * conversion_rates[from_currency]
    # Convert INR to target currency
    converted_amount = amount_in_inr / conversion_rates[to_currency]
    
    st.success(f"{amount:.2f} {from_currency} = {converted_amount:.2f} {to_currency}")