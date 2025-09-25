import streamlit as st
import pandas as pd
from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# -----------------------
# Menu
# -----------------------
menu = {
    "Burger 🍔": 120,
    "Pizza 🍕": 250,
    "Pasta 🍝": 180,
    "French Fries 🍟": 90,
    "Coke 🥤": 50
}

st.title("🍴 Restaurant Order & Billing App")

# -----------------------
# User Order Section
# -----------------------
st.header("Menu")
order = {}

for item, price in menu.items():
    qty = st.number_input(f"{item} - ₹{price}", min_value=0, max_value=20, step=1, key=item)
    if qty > 0:
        order[item] = {"qty": qty, "price": price}

# -----------------------
# Bill Summary
# -----------------------
if order:
    st.subheader("🧾 Bill Summary")
    bill_data = []
    subtotal = 0
    
    for item, details in order.items():
        total_price = details["qty"] * details["price"]
        bill_data.append([item, details["qty"], details["price"], total_price])
        subtotal += total_price
    
    tax = round(subtotal * 0.1, 2)  # 10% tax
    grand_total = subtotal + tax
    
    df = pd.DataFrame(bill_data, columns=["Item", "Quantity", "Unit Price", "Total"])
    st.table(df)
    
    st.write(f"**Subtotal:** ₹{subtotal}")
    st.write(f"**Tax (10%):** ₹{tax}")
    st.write(f"**Grand Total:** ₹{grand_total}")

    # -----------------------
    # CSV Export
    # -----------------------
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("📥 Download Invoice (CSV)", data=csv, file_name="invoice.csv", mime="text/csv")

    # -----------------------
    # PDF Export
    # -----------------------
    def generate_pdf(df, subtotal, tax, grand_total):
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        elements = []
        styles = getSampleStyleSheet()
        
        elements.append(Paragraph("Restaurant Invoice 🍽️", styles['Title']))
        elements.append(Spacer(1, 12))
        
        # Table for items
        data = [["Item", "Quantity", "Unit Price", "Total"]] + df.values.tolist()
        table = Table(data, colWidths=[150, 80, 80, 80])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), colors.grey),
            ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
            ('ALIGN',(0,0),(-1,-1),'CENTER'),
            ('GRID', (0,0), (-1,-1), 1, colors.black),
            ('BACKGROUND',(0,1),(-1,-1),colors.beige),
        ]))
        elements.append(table)
        elements.append(Spacer(1, 12))
        
        elements.append(Paragraph(f"Subtotal: ₹{subtotal}", styles['Normal']))
        elements.append(Paragraph(f"Tax (10%): ₹{tax}", styles['Normal']))
        elements.append(Paragraph(f"Grand Total: ₹{grand_total}", styles['Heading2']))
        
        doc.build(elements)
        pdf = buffer.getvalue()
        buffer.close()
        return pdf

    pdf = generate_pdf(df, subtotal, tax, grand_total)
    st.download_button("📥 Download Invoice (PDF)", data=pdf, file_name="invoice.pdf", mime="application/pdf")
else:
    st.info("Please select at least one item to generate bill.")
