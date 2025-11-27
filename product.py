def get_product_info(emp_id, name, Quantity, price):
    return f" Product ID : {emp_id},\n Product Name : {name},\n Quantity : {Quantity},\n Price : {price}"

print(get_product_info("PROD202", "Laptop", 10, 65000))