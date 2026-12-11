    # CIS 211 Lab 5 - Bright Bakery Interactive Order Calculator
# Complete the TODO sections using the Lab 5 instructions.
# Add at least THREE explanatory comments of your own.

import streamlit as st

# Supplied data: keep these products, prices and sample counts unchanged.
menu = {
    "cupcake": 3.75,
    "cookie": 2.00,
    "muffin": 2.75,
    "scone": 3.25,
    "brownie": 3.00,
}

sample_sales = {
    "Product": ["cupcake", "cookie", "muffin", "scone", "brownie"],
    "Units sold": [18, 30, 12, 10, 15],
}


def apply_discount(subtotal):
    """Return the remaining item subtotal after any eligible discount."""
    if subtotal >= 50.00:
        return subtotal * 0.90
    return subtotal
    # TODO 1: Follow Step 4. Replace pass with your calculation and return.
    pass


def shipping_fee(subtotal):
    """Return the Delivery fee, using the ORIGINAL item subtotal."""
    if subtotal >= 35.00:
        return 0.00
    return 5.99
    # TODO 2: Follow Step 4. Replace pass with your decision and return.
    pass


st.title("Bright Bakery Interactive Order Calculator")
st.caption("A class practice app that calculates a quote.")
st.info("Starter file loaded. Complete the TODO sections before submitting.")

# TODO 3 - Step 5: Put the required controls in a sidebar.
# Collect customer_name, product, quantity, fulfillment and show_chart.
# Keep quantity an integer from 1 through 30.

customer_name = st.sidebar.text_input(
    "Customer name",
    value=""
)
st.sidebar.header("Customer Order Details")

product = st.sidebar.selectbox(
    "Choose a product",
    list(menu.keys())
)

quantity = st.sidebar.number_input
unit_price = menu[product]
fulfillment = st.sidebar.selectbox(
    "Fulfillment",
    options=["Pickup", "Delivery"]
)
unit_price = menu[product]
# TODO 4 - Step 6: Calculate unit_price, subtotal and discounted_subtotal.
# Call your functions. Calculate discount_amount, delivery_fee and total.
# Pickup costs 0; Delivery uses shipping_fee(subtotal).

st.write("Delivery for 34.99:", shipping_fee(34.99))
st.write("Delivery for 35.00:", shipping_fee(35.00))
st.write("Items after discount for 49.99:", apply_discount(49.99))
st.write("Items after discount for 50.00:", apply_discount(50.00))

# TODO 5 - Step 7: Show the quote in two columns with dollars to 2 decimals.
# Include product, quantity, unit price, fulfillment, subtotal, discount,
# delivery fee and final total. Keep this outside the button block.

st.header("Your Order Quote")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Order Details")
    st.write("Product:", product.title())
    st.write("Quantity:", quantity)
    st.write("Unit Price:", f"${unit_price:.2f}")
    st.write("Fulfillment:", fulfillment)


# TODO 6 - Step 8: Build and display the menu table from the menu dictionary.
# Add a clearly labeled fictional sample-sales chart controlled by show_chart.
st.header("Bakery Menu")

menu_table = {
    "Product": list(menu.keys()),
    "Price": [f"${price:.2f}" for price in menu.values()]
}

st.table(menu_table)

show_chart = st.sidebar.checkbox(
    "Show sample sales chart",
    value=True
)

if show_chart:
    st.header("Fictional Sample Sales Chart")
    st.caption("These are sample figures for classroom practice only.")

    st.bar_chart(
        {
            "Units Sold": sample_sales["Units sold"]
        },
        x=None
    )

if st.button("Check Quote"):
    if not customer_name.strip():
        st.warning("Please enter your name or nickname before checking your quote.")
    else:
        st.success(f"Quote checked successfully for {customer_name.strip()}!")

        st.info(
            "This is a price estimate only. "
            "No order has been saved, submitted, or paid for."
        )

# TODO 7 - Step 9: Add a Check quote button.
# Warn if customer_name is blank or spaces only. Otherwise show a check message.
# Do not claim that an order was saved, submitted or paid for.
#Might be the most challenging assignment you put out
#I couldn't find away to put the other column on the page
#Pickup and Delivery was kinda of difficult


# TODO 8: Test, add your own comments and remove the starter info message.
# Do not upload your submission report or screenshots to this public repository.
