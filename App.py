import streamlit as st
import pandas as pd
import uuid

# -----------------------
# Page Configuration
# -----------------------
st.set_page_config(page_title="Daily Dabba", page_icon="🍱", layout="wide")

st.title("🍱 Daily Dabba - Online Food Ordering System")
st.markdown("---")

# -----------------------
# Customer Details
# -----------------------
st.header("👤 Customer Details")

name = st.text_input("Customer Name")
phone = st.text_input("Phone Number")
email = st.text_input("Email")
address = st.text_area("Delivery Address")

google_location = st.text_input(
    "Google Maps Location Link",
    placeholder="https://maps.google.com/....."
)

# -----------------------
# Delivery Details
# -----------------------
st.header("📅 Delivery Details")

delivery_date = st.date_input("Delivery Date")

meal_time = st.radio(
    "Meal",
    ["Lunch", "Dinner"],
    horizontal=True
)

# -----------------------
# Food Selection
# -----------------------
st.header("🍛 Select Your Meal")

menu = st.selectbox(
    "Meal Type",
    ["Veg", "Non-Veg"]
)

food_type = st.radio(
    "Choose Base",
    ["Rice", "Roti"],
    horizontal=True
)

qty = st.number_input(
    "Quantity",
    min_value=1,
    value=1,
    step=1
)

special_instruction = st.text_area(
    "Special Instruction",
    placeholder="Less spicy, No onion, Extra salad..."
)

# -----------------------
# Pricing Logic
# -----------------------
if menu == "Veg" and food_type == "Rice":
    price = 79

elif menu == "Veg" and food_type == "Roti":
    price = 69

elif menu == "Non-Veg" and food_type == "Rice":
    price = 99

elif menu == "Non-Veg" and food_type == "Roti":
    price = 109

subtotal = price * qty

# -----------------------
# Payment
# -----------------------
st.header("💳 Payment")

payment_method = st.selectbox(
    "Payment Method",
    [
        "Cash on Delivery",
        "UPI",
        "Card",
        "Net Banking"
    ]
)

# -----------------------
# Coupon
# -----------------------
coupon = st.text_input("Coupon Code (Optional)")

discount = 0

if coupon.upper() == "WELCOME10":
    discount = 10

discount_amount = subtotal * discount / 100
total = subtotal - discount_amount

# -----------------------
# Live Bill Preview
# -----------------------
st.markdown("---")
st.subheader("💰 Bill Preview")

col1, col2, col3 = st.columns(3)

col1.metric("Price Per Meal", f"₹{price}")
col2.metric("Quantity", qty)
col3.metric("Subtotal", f"₹{subtotal:.2f}")

if discount > 0:
    st.success(f"Coupon Applied: {discount}% OFF")

st.metric("Grand Total", f"₹{total:.2f}")

st.markdown("---")

# -----------------------
# Place Order
# -----------------------
if st.button("✅ Place Order"):

    order_id = str(uuid.uuid4())[:8].upper()

    st.success("🎉 Order Placed Successfully!")

    st.header("🧾 Order Summary")

    st.info(f"Order ID : {order_id}")

    st.subheader("👤 Customer Details")
    st.write(f"**Name:** {name}")
    st.write(f"**Phone:** {phone}")
    st.write(f"**Email:** {email}")
    st.write(f"**Address:** {address}")
    st.write(f"**Google Location:** {google_location}")

    st.subheader("🍛 Meal Details")
    st.write(f"**Delivery Date:** {delivery_date}")
    st.write(f"**Meal Time:** {meal_time}")
    st.write(f"**Meal Type:** {menu}")
    st.write(f"**Base:** {food_type}")
    st.write(f"**Quantity:** {qty}")
    st.write(f"**Special Instruction:** {special_instruction}")
    st.write(f"**Payment Method:** {payment_method}")

    st.markdown("---")

    st.subheader("💵 Bill Details")

    bill = pd.DataFrame({
        "Description": [
            "Price Per Meal",
            "Quantity",
            "Subtotal",
            "Discount",
            "Grand Total"
        ],
        "Amount": [
            f"₹{price}",
            qty,
            f"₹{subtotal:.2f}",
            f"₹{discount_amount:.2f}",
            f"₹{total:.2f}"
        ]
    })

    st.table(bill)

    # -----------------------
    # WhatsApp Message
    # -----------------------
    whatsapp_msg = f"""
🍱 DAILY DABBA ORDER

Order ID : {order_id}

Customer Name : {name}

Phone : {phone}

Email : {email}

Delivery Date : {delivery_date}

Meal Time : {meal_time}

Meal Type : {menu}

Base : {food_type}

Price Per Meal : ₹{price}

Quantity : {qty}

Subtotal : ₹{subtotal:.2f}

Discount : ₹{discount_amount:.2f}

Grand Total : ₹{total:.2f}

Delivery Address:
{address}

Google Location:
{google_location}

Special Instruction:
{special_instruction}

Payment Method:
{payment_method}

Thank You for Ordering with Daily Dabba ❤️
"""

    st.subheader("📱 WhatsApp Order Message")

    st.code(whatsapp_msg)

    st.download_button(
        "⬇ Download Invoice",
        whatsapp_msg,
        file_name=f"Invoice_{order_id}.txt",
        mime="text/plain"
    )

    # -----------------------
    # Order Table
    # -----------------------
    order_data = {
        "Order ID": [order_id],
        "Customer": [name],
        "Phone": [phone],
        "Meal": [meal_time],
        "Type": [menu],
        "Base": [food_type],
        "Price": [price],
        "Qty": [qty],
        "Subtotal": [subtotal],
        "Discount": [discount_amount],
        "Total": [total]
    }

    df = pd.DataFrame(order_data)

    st.subheader("📋 Order Details")

    st.dataframe(df, use_container_width=True)