import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import backend as bk
from streamlit_option_menu import option_menu

# ===============================
# LOGIN SYSTEM
# ===============================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login():
    co1, co2 = st.columns([1, 1])

    # LEFT SIDE (LOGIN BOX)
    with co1:
        st.markdown("""
        <h1 style='margin-top:50px;'>🔐 Login System</h1>
        <p>Car Showroom management system</p>
        """, unsafe_allow_html=True)

        st.markdown("### Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Log in"):
            if username == "admin" and password == "1234":
                st.session_state.logged_in = True
                st.success("Login Successful")
                st.rerun()
            else:
                st.error("Invalid Credentials")

    # RIGHT SIDE (IMAGE)
    with co2:
        st.markdown("""
        <h1 style='margin-top:5px;'></h1>
        """, unsafe_allow_html=True)
        st.image("img.png", width="stretch")

def logout():
    st.session_state.logged_in = False
    st.rerun()

if not st.session_state.logged_in:
    login()
    st.stop()

# ===============================
# PAGE SETTINGS
# ===============================
st.set_page_config(page_title="Car Showroom System", layout="wide")

# ===============================
# STYLE
# ===============================
st.markdown("""
<style>
.main {
    background-color: #0e1117;
    color: white;
}
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 8px;
    height: 40px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# ===============================
# TITLE + LOGOUT
# ===============================
st.title("🚗 Car Showroom Management System")
st.sidebar.button("Logout", on_click=logout)

# ===============================
# MENU
# ===============================

with st.sidebar:
    menu = option_menu(
        menu_title="Menu",
        options=[
            "Dashboard",
            "Cars",
            "Customers",
            "Sales",
            "Service Center",
            "Analytics"
        ],
        icons=[
            "house",
            "car-front",
            "people",
            "cash",
            "tools",
            "bar-chart"
        ],
        menu_icon="menu-button",
        default_index=0,
    )

# ===============================
# DASHBOARD
# ===============================
if menu == "Dashboard":
    st.header("📊 Dashboard")

    total_rev = bk.total_revenue()
    cars = bk.get_all_cars()
    customers = bk.get_all_customers()

    col1, col2, col3 = st.columns(3, vertical_alignment = 'center')

    col1.metric("💰 Revenue", f"₹{int(total_rev):,}", border = True)
    col2.metric("🚗 Cars", len(cars), border = True)
    col3.metric("👤 Customers", len(customers), border = True)

    empty = st.columns(1, border=False)[0]    #Empty Column For Spacing

    r2_col1  = st.columns(1, border= True)[0]
    df = pd.read_csv("cars_inventory.csv", usecols=["Car_Type", "Brand"])
    
    r2_col1.subheader("Type of Cars from Brands", text_alignment= "center")
    r2_col1.line_chart(df, x = "Brand", y= "Car_Type")

# ===============================
# CARS MODULE
# ===============================
elif menu == "Cars":
    st.header("🚗 Cars Management")

    option = st.selectbox("Choose Option", [
        "View All Cars",
        "Add Car",
        "Update Stock",
        "Delete Car",
        "Search by Brand"
    ])

    if option == "View All Cars":
        st.dataframe(bk.get_all_cars())

    elif option == "Add Car":
        brand = st.text_input("Brand")
        model = st.text_input("Model")
        car_type = st.text_input("Car Type")
        fuel = st.text_input("Fuel Type")
        price = st.number_input("Price")
        qty = st.number_input("Quantity")

        if st.button("Add Car"):
            data = {
                "Car_ID": int(pd.Timestamp.now().timestamp()),
                "Brand": brand,
                "Model": model,
                "Car_Type": car_type,
                "Fuel_Type": fuel,
                "Price": price,
                "Quantity": qty
            }
            bk.add_car(data)
            st.success("Car Added")

    elif option == "Update Stock":
        car_id = st.number_input("Car ID")
        qty = st.number_input("New Quantity")

        if st.button("Update"):
            bk.update_car_stock(int(car_id), int(qty))
            st.success("Stock Updated")

    elif option == "Delete Car":
        car_id = st.number_input("Car ID")

        if st.button("Delete"):
            bk.delete_car(int(car_id))
            st.success("Car Deleted")

    elif option == "Search by Brand":
        brand = st.text_input("Enter Brand")

        if st.button("Search"):
            st.dataframe(bk.get_cars_by_brand(brand))


# ===============================
# CUSTOMER MODULE
# ===============================
elif menu == "Customers":
    st.header("👤 Customer Management")

    option = st.selectbox("Choose Option", [
        "View All",
        "Add Customer",
        "Delete Customer",
        "Search by Phone",
        "Search by Email"
    ])

    if option == "View All":
        st.dataframe(bk.get_all_customers())

    elif option == "Add Customer":
        name = st.text_input("Name")
        phone = st.text_input("Phone")
        email = st.text_input("Email")
        city = st.text_input("City")

        if st.button("Add Customer"):
            data = {
                "Customer_ID": int(pd.Timestamp.now().timestamp()),
                "Name": name,
                "Phone": int(phone),
                "Email": email,
                "City": city
            }
            bk.add_customer(data)
            st.success("Customer Added")

    elif option == "Delete Customer":
        cid = st.number_input("Customer ID")

        if st.button("Delete"):
            bk.delete_customer(int(cid))
            st.success("Customer Deleted")

    elif option == "Search by Phone":
        phone = st.text_input("Phone")

        if st.button("Search"):
            st.dataframe(bk.search_by_phone(phone))

    elif option == "Search by Email":
        email = st.text_input("Email")

        if st.button("Search"):
            st.dataframe(bk.search_by_email(email))


# ===============================
# SALES MODULE
# ===============================
elif menu == "Sales":
    st.header("💰 Sales")

    cars_df = bk.get_all_cars()
    customers_df = bk.get_all_customers()

    car_id = st.selectbox("Select Car ID", cars_df["Car_ID"])
    customer_id = st.selectbox("Select Customer ID", customers_df["Customer_ID"])
    price = st.number_input("Sale Price")
    discount = st.number_input("Discount")

    if st.button("Record Sale"):
        data = {
            "Sale_ID": int(pd.Timestamp.now().timestamp()),
            "Car_ID": int(car_id),
            "Customer_ID": int(customer_id),
            "Sale_Price": price,
            "Discount": discount,
            "Sale_Date": str(pd.Timestamp.now().date()),
            "Payment_Mode": "Cash"
        }

        result = bk.record_sale(data)
        st.success(result)

        bill = bk.generate_bill(data)
        st.info(f"Bill Created: {bill}")

        with open(bill, "r") as f:
            st.download_button("Download Bill", f, file_name=bill)


# ===============================
# SERVICE CENTER MODULE
# ===============================
elif menu == "Service Center":
    st.header("🛠 Service Center")

    option = st.selectbox("Choose Option", [
        "Add Service Record",
        "Pending Services",
        "Completed Services",
        "Total Service Cost"
    ])

    if option == "Add Service Record":
        car_id = st.number_input("Car ID")
        customer_id = st.number_input("Customer ID")
        service_type = st.text_input("Service Type")
        cost = st.number_input("Service Cost")
        status = st.selectbox("Status", ["Pending", "Completed"])

        if st.button("Add Service"):
            data = {
                "Service_ID": int(pd.Timestamp.now().timestamp()),
                "Car_ID": int(car_id),
                "Customer_ID": int(customer_id),
                "Service_Type": service_type,
                "Total_Cost": cost,
                "Service_Status": status
            }

            bk.add_service(data)
            st.success("Service Added")

    elif option == "Pending Services":
        st.dataframe(bk.pending_services())

    elif option == "Completed Services":
        st.dataframe(bk.completed_services())

    elif option == "Total Service Cost":
        total = bk.service_cost_total()
        st.metric("Total Service Revenue", f"₹{int(total):,}")


# ===============================
# ANALYTICS MODULE
# ===============================
elif menu == "Analytics":
    st.header("📈 Analytics")

    st.subheader("Top Cities")
    st.dataframe(bk.top_city())

    c1,c2 = st.columns([1,1])
    empty2 = st.columns(1, border=False)[0]
    c4 = st.columns(1)[0]

    c1.subheader("Car Type Distribution")
    data = bk.car_type_sales()

    
    fig, ax = plt.subplots(figsize=(8,6.8),facecolor = "#464646")
    ax.set_facecolor("#464646")
    data.plot(kind='bar', ax=ax, color = "#ff6e01")

    ax.set_xlabel("X-axis", color="white")
    ax.set_ylabel("Y-axis", color="white")

    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    c1.pyplot(fig, use_container_width= False)

    empty2.metric("","")

    c2.subheader("Fuel Distribution")
    fuel = bk.fuel_sales()

    fig2, ax2 = plt.subplots(facecolor = "#464646")
    colours = ["#F72585","#B5179E","#4895EF","#4CC9F0"]
    fuel.plot(kind='pie', autopct='%1.1f%%', ax=ax2, textprops = {'color': 'white'}, colors= colours)
    
    ax2.tick_params(axis='x', colors='white')
    ax2.tick_params(axis='y', colors='white')
    c2.pyplot(fig2)

    
# Load data
    cars = pd.read_csv("cars_inventory.csv")
    sales = pd.read_csv("sales_transactions.csv")

# Merge to get Car_Type
    merged = pd.merge(sales, cars, on="Car_ID")

# Convert date
    merged["Sale_Date"] = pd.to_datetime(merged["Sale_Date"], errors='coerce')

# Group data (Date vs Car Type)
    grouped = merged.groupby(["Sale_Date", "Car_Type"])["Final_Price"].sum().unstack()

# Fill missing values
    grouped = grouped.fillna(0)

# Plot
    # Plot
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(10,4))

    grouped.plot(ax=ax, linewidth=2)

    ax.set_title("Car Type Sales Over Time")
    ax.set_xlabel("Date")
    ax.set_ylabel("Sales")
    ax.legend(title="Car Type")
    ax.grid(True)

# 👉 Put graph in column 1
    c4.subheader("📈 Car Type Sales Trend")
    c4.pyplot(fig)


    #id - admin
    #pswd - 1234
    #streamlit run app.py