import pandas as pd

# =========================================================
# FILE PATHS
# =========================================================
cars_file = "cars_inventory.csv"
customers_file = "customer_details.csv"
sales_file = "sales_transactions.csv"
service_file = "service_records.csv"


# =========================================================
# LOAD / SAVE SYSTEM
# =========================================================
def load_data():
    cars = pd.read_csv(cars_file)
    customers = pd.read_csv(customers_file)
    sales = pd.read_csv(sales_file)
    service = pd.read_csv(service_file)
    return cars, customers, sales, service


def save_all(cars, customers, sales, service):
    cars.to_csv(cars_file, index=False)
    customers.to_csv(customers_file, index=False)
    sales.to_csv(sales_file, index=False)
    service.to_csv(service_file, index=False)


# =========================================================
# CARS MODULE (ADVANCED)
# =========================================================
def get_all_cars():
    cars, _, _, _ = load_data()
    return cars


def get_cars_by_brand(brand):
    cars, _, _, _ = load_data()
    return cars[cars["Brand"].str.lower() == brand.lower()]


def get_cars_by_type(car_type):
    cars, _, _, _ = load_data()
    return cars[cars["Car_Type"].str.lower() == car_type.lower()]


def get_cars_by_fuel(fuel):
    cars, _, _, _ = load_data()
    return cars[cars["Fuel_Type"].str.lower() == fuel.lower()]


def get_cars_by_price(min_p, max_p):
    cars, _, _, _ = load_data()
    return cars[(cars["Price"] >= min_p) & (cars["Price"] <= max_p)]


def get_cars_by_year(year):
    cars, _, _, _ = load_data()
    return cars[cars["Year"] == year]


def advanced_car_filter(brand=None, car_type=None, fuel=None, min_price=None, max_price=None):
    cars, _, _, _ = load_data()

    if brand:
        cars = cars[cars["Brand"].str.lower() == brand.lower()]
    if car_type:
        cars = cars[cars["Car_Type"].str.lower() == car_type.lower()]
    if fuel:
        cars = cars[cars["Fuel_Type"].str.lower() == fuel.lower()]
    if min_price:
        cars = cars[cars["Price"] >= min_price]
    if max_price:
        cars = cars[cars["Price"] <= max_price]

    return cars


def get_available_cars():
    cars, _, _, _ = load_data()
    return cars[cars["Quantity"] > 0]


def low_stock_cars(threshold=5):
    cars, _, _, _ = load_data()
    return cars[cars["Quantity"] <= threshold]


def total_cars_count():
    cars, _, _, _ = load_data()
    return len(cars)


def total_stock_quantity():
    cars, _, _, _ = load_data()
    return cars["Quantity"].sum()


def brand_distribution():
    cars, _, _, _ = load_data()
    return cars["Brand"].value_counts()


def fuel_distribution():
    cars, _, _, _ = load_data()
    return cars["Fuel_Type"].value_counts()


def type_distribution():
    cars, _, _, _ = load_data()
    return cars["Car_Type"].value_counts()


def add_car(data):
    cars, customers, sales, service = load_data()
    cars = pd.concat([cars, pd.DataFrame([data])], ignore_index=True)
    save_all(cars, customers, sales, service)


def update_car_stock(car_id, qty):
    cars, customers, sales, service = load_data()
    cars.loc[cars["Car_ID"] == car_id, "Quantity"] = qty
    save_all(cars, customers, sales, service)


def update_car_price(car_id, price):
    cars, customers, sales, service = load_data()
    cars.loc[cars["Car_ID"] == car_id, "Price"] = price
    save_all(cars, customers, sales, service)


def delete_car(car_id):
    cars, customers, sales, service = load_data()
    cars = cars[cars["Car_ID"] != car_id]
    save_all(cars, customers, sales, service)


# =========================================================
# CUSTOMER MODULE (ADVANCED)
# =========================================================
def get_all_customers():
    _, customers, _, _ = load_data()
    return customers


def get_customer_by_id(cid):
    _, customers, _, _ = load_data()
    return customers[customers["Customer_ID"] == cid]


def search_by_phone(phone):
    _, customers, _, _ = load_data()
    return customers[customers["Phone"] == int(phone)]


def search_by_email(email):
    _, customers, _, _ = load_data()
    return customers[customers["Email"].str.lower() == email.lower()]


def customers_by_city(city):
    _, customers, _, _ = load_data()
    return customers[customers["City"].str.lower() == city.lower()]


def customers_by_state(state):
    _, customers, _, _ = load_data()
    return customers[customers["State"].str.lower() == state.lower()]


def customers_by_income(min_income):
    _, customers, _, _ = load_data()
    return customers[customers["Annual_Income"] >= min_income]


def gender_distribution():
    _, customers, _, _ = load_data()
    return customers["Gender"].value_counts()


def customer_city_distribution():
    _, customers, _, _ = load_data()
    return customers["City"].value_counts()


def add_customer(data):
    cars, customers, sales, service = load_data()
    customers = pd.concat([customers, pd.DataFrame([data])], ignore_index=True)
    save_all(cars, customers, sales, service)


def update_customer_city(cid, city):
    cars, customers, sales, service = load_data()
    customers.loc[customers["Customer_ID"] == cid, "City"] = city
    save_all(cars, customers, sales, service)


def delete_customer(cid):
    cars, customers, sales, service = load_data()
    customers = customers[customers["Customer_ID"] != cid]
    save_all(cars, customers, sales, service)


# =========================================================
# SALES MODULE (ADVANCED)
# =========================================================
def record_sale(data):
    cars, customers, sales, service = load_data()

    if data["Car_ID"] not in cars["Car_ID"].values:
        return "Car not found"

    if data["Customer_ID"] not in customers["Customer_ID"].values:
        return "Customer not found"

    if cars.loc[cars["Car_ID"] == data["Car_ID"], "Quantity"].values[0] <= 0:
        return "Out of stock"

    cars.loc[cars["Car_ID"] == data["Car_ID"], "Quantity"] -= 1

    gst = data["Sale_Price"] * 0.18
    final = data["Sale_Price"] + gst - data["Discount"]

    data["GST"] = gst
    data["Final_Price"] = final

    sales = pd.concat([sales, pd.DataFrame([data])], ignore_index=True)

    save_all(cars, customers, sales, service)

    return "Sale Recorded"


def total_revenue():
    _, _, sales, _ = load_data()
    return sales["Final_Price"].sum()


def average_sale_value():
    _, _, sales, _ = load_data()
    return sales["Final_Price"].mean()


def highest_sale():
    _, _, sales, _ = load_data()
    return sales.sort_values(by="Final_Price", ascending=False).head(1)


def monthly_sales():
    _, _, sales, _ = load_data()
    sales["Sale_Date"] = pd.to_datetime(sales["Sale_Date"], errors='coerce')
    return sales.groupby(sales["Sale_Date"].dt.month)["Final_Price"].sum()


def payment_mode_distribution():
    _, _, sales, _ = load_data()
    return sales["Payment_Mode"].value_counts()


# =========================================================
# SERVICE MODULE
# =========================================================
def add_service(data):
    cars, customers, sales, service = load_data()
    service = pd.concat([service, pd.DataFrame([data])], ignore_index=True)
    save_all(cars, customers, sales, service)


def pending_services():
    _, _, _, service = load_data()
    return service[service["Service_Status"] == "Pending"]


def completed_services():
    _, _, _, service = load_data()
    return service[service["Service_Status"] == "Completed"]


def service_cost_total():
    _, _, _, service = load_data()
    return service["Total_Cost"].sum()


# =========================================================
# ANALYTICS
# =========================================================
def top_city():
    _, customers, sales, _ = load_data()
    merged = pd.merge(sales, customers, on="Customer_ID")
    return merged["City"].value_counts()


def top_selling_car():
    _, _, sales, _ = load_data()
    return sales["Car_ID"].value_counts().head(1)


def car_type_sales():
    cars, _, sales, _ = load_data()
    merged = pd.merge(sales, cars, on="Car_ID")
    return merged["Car_Type"].value_counts()


def fuel_sales():
    cars, _, sales, _ = load_data()
    merged = pd.merge(sales, cars, on="Car_ID")
    return merged["Fuel_Type"].value_counts()


# =========================================================
# EXPORT SYSTEM
# =========================================================
def export_sales_report():
    _, _, sales, _ = load_data()
    sales.to_csv("sales_report_export.csv", index=False)


def export_customer_report():
    _, customers, _, _ = load_data()
    customers.to_csv("customer_report_export.csv", index=False)


# =========================================================
# BILL GENERATION
# =========================================================
def generate_bill(data):
    filename = f"bill_{data['Sale_ID']}.txt"

    with open(filename, "w") as f:
        f.write("===== CAR SHOWROOM INVOICE =====\n\n")
        f.write(f"Sale ID: {data['Sale_ID']}\n")
        f.write(f"Customer ID: {data['Customer_ID']}\n")
        f.write(f"Car ID: {data['Car_ID']}\n\n")

        f.write(f"Base Price: {data['Sale_Price']}\n")
        f.write(f"GST: {data['GST']}\n")
        f.write(f"Discount: {data['Discount']}\n")
        f.write(f"Final Price: {data['Final_Price']}\n")

    return filename


# =========================================================
# TEST BLOCK
# =========================================================
if __name__ == "__main__":
    print("System Running Successfully")
    print("Revenue:", total_revenue())

    #add login system”