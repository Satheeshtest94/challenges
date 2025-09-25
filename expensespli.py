import streamlit as st

def basic_split():
    st.header("💰 Basic Expense Split")
    total = st.number_input("Enter total expense amount (₹):", min_value=0.0, format="%.2f")
    people = st.number_input("Enter number of people:", min_value=1, step=1)

    if st.button("Calculate Basic Split"):
        if people > 0:
            share = total / people
            st.success(f"Each person should pay: ₹{share:.2f}")

def detailed_split():
    st.header("🧾 Detailed Expense Split")
    people = st.number_input("Enter number of people:", min_value=1, step=1)
    
    contributions = {}
    if people:
        for i in range(int(people)):
            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input(f"Name of person {i+1}:", key=f"name_{i}")
            with col2:
                amount = st.number_input(f"Contribution by {name or f'Person {i+1}'} (₹):", min_value=0.0, format="%.2f", key=f"amount_{i}")
            if name:
                contributions[name] = amount

        if st.button("Calculate Detailed Split"):
            if len(contributions) == people:
                total = sum(contributions.values())
                fair_share = total / people

                st.subheader("💡 Summary")
                st.write(f"**Total Expense:** ₹{total:.2f}")
                st.write(f"**Each person should ideally pay:** ₹{fair_share:.2f}")

                st.subheader("📊 Balances")
                for name, paid in contributions.items():
                    balance = paid - fair_share
                    if balance > 0:
                        st.success(f"{name} should GET back ₹{balance:.2f}")
                    elif balance < 0:
                        st.warning(f"{name} should PAY ₹{-balance:.2f}")
                    else:
                        st.info(f"{name} is settled up.")
            else:
                st.error("Please enter all names and contributions.")

def main():
    st.title("🔄 Expense Splitter")
    st.write("Split group expenses fairly using this tool.")

    mode = st.radio("Choose mode:", ("Basic Split", "Detailed Split"))

    if mode == "Basic Split":
        basic_split()
    elif mode == "Detailed Split":
        detailed_split()

if __name__ == "__main__":
    main()

