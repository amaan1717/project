# Day 5 - Task 1: Build Invoice Using *args and **kwargs

def build_invoice(customer_name, *args, **kwargs):
    total = sum(args)

    print("Customer Name:", customer_name)
    print("Item Prices:", args)
    print("Total Amount:", total)

    print("Extra Details:")
    for key, value in kwargs.items():
        print(key, ":", value)

build_invoice(
    "Arshil",
    500, 300, 200, 150,
    discount=100,
    tax=50
)
