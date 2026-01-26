def order_summary(*items, **details):
    print("Items:")
    for item in items:
        print("-", item)

    print("\nDetails:")
    for key, value in details.items():
        print(key, ":", value)


order_summary(
    "Laptop", "Mouse", "Keyboard",
    customer="Gurmukh",
    location="India"
)
