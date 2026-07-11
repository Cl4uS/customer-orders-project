# Customer Order Analyzer
# Beginner version using Python built-in data structures

print("Customer Order Analyzer")

customer_names = [
    "Alice",
    "Bob",
    "Carlos",
    "Diana",
    "Emma",
    "Frank",
    "Grace",
    "Henry",
]

print(customer_names)

orders = [
    ("Alice", "Laptop Stand", 65.00, "Electronics"),
    ("Alice", "Jacket", 55.00, "Clothing"),
    ("Alice", "Desk Lamp", 30.00, "Home Essentials"),

    ("Bob", "T-Shirt", 25.00, "Clothing"),
    ("Bob", "Blender", 45.00, "Home Essentials"),

    ("Carlos", "USB Cable", 15.00, "Electronics"),
    ("Carlos", "Socks", 10.00, "Clothing"),

    ("Diana", "Headphones", 80.00, "Electronics"),
    ("Diana", "Jeans", 40.00, "Clothing"),

    ("Emma", "Coffee Maker", 50.00, "Home Essentials"),
    ("Emma", "Dress", 45.00, "Clothing"),

    ("Frank", "USB Cable", 15.00, "Electronics"),
    ("Frank", "T-Shirt", 25.00, "Clothing"),
    ("Frank", "Pillow", 20.00, "Home Essentials"),

    ("Grace", "Keyboard", 70.00, "Electronics"),
    ("Grace", "T-Shirt", 25.00, "Clothing"),
    ("Grace", "Desk Lamp", 30.00, "Home Essentials"),

    ("Henry", "Mug", 12.00, "Home Essentials"),
    ("Henry", "Socks", 10.00, "Clothing"),
]

# Create a dictionary with one empty product list per customer
customer_products = {}

for customer in customer_names:
    customer_products[customer] = []

for customer, product, price, category in orders:
    customer_products[customer].append(product)

print("\nProducts ordered by customer:")

for customer, products in customer_products.items():
    print(customer, ":", products)

# Map each product to its category
product_categories = {}

for customer, product, price, category in orders:
    product_categories[product] = category

# Extract unique categories
unique_categories = set(product_categories.values())

print("\nAvailable product categories:")

for category in sorted(unique_categories):
    print("-", category)

# Calculate total spending for each customer
customer_totals = {}

for customer in customer_names:
    customer_totals[customer] = 0.0

for customer, product, price, category in orders:
    customer_totals[customer] += price

print("\nTotal spending by customer:")

for customer, total in customer_totals.items():
    print(customer, ":", f"${total:.2f}")

# Classify customers based on total spending
customer_classifications = {}

for customer, total in customer_totals.items():
    if total > 100:
        customer_classifications[customer] = "High-value buyer"
    elif total >= 50:
        customer_classifications[customer] = "Moderate buyer"
    else:
        customer_classifications[customer] = "Low-value buyer"

print("\nCustomer classifications:")

for customer, classification in customer_classifications.items():
    print(customer, ":", classification)

# Calculate total revenue by product category
category_revenue = {}

for category in unique_categories:
    category_revenue[category] = 0.0

for customer, product, price, category in orders:
    category_revenue[category] += price

print("\nRevenue by category:")

for category, revenue in category_revenue.items():
    print(category, ":", f"${revenue:.2f}")

total_revenue = sum(category_revenue.values())

print("Total revenue:", f"${total_revenue:.2f}")

# Extract unique products from all orders
unique_products = set()
for customer, product, price, category in orders:
    unique_products.add(product)

print("\nUnique products:")

for product in sorted(unique_products):
    print("-", product)

electronics_customers = []

for customer, product, price, category in orders:
    if category == "Electronics":
        electronics_customers.append(customer)

# Find customers who purchased each category using comprehensions
category_customers = {
    category: [
        customer
        for customer in customer_names
        if any(
            order_customer == customer and order_category == category
            for order_customer, product, price, order_category in orders
        )
    ]
    for category in sorted(unique_categories)
}

print("\nCustomers by category:")

for category, customers in category_customers.items():
    print(f"\n{category}:")
    
    for customer in customers:
        print("-", customer)
    
    print("Number of customers:", len(customers))

# Identify the top three highest-spending customers
sorted_customers = sorted(
    customer_totals.items(),
    key=lambda customer_item: customer_item[1],
    reverse=True
)

top_three_customers = sorted_customers[:3]

print("\nTop three highest-spending customers:")

position = 1

for customer, total in top_three_customers:
    print(position, "-", customer, ":", f"${total:.2f}")
    position += 1

# Convert category customer lists into sets
electronics_set = set(category_customers["Electronics"])
clothing_set = set(category_customers["Clothing"])
home_essentials_set = set(category_customers["Home Essentials"])

# Find customers who purchased both electronics and clothing
electronics_and_clothing = electronics_set & clothing_set

# Find customers who purchased from multiple categories
multiple_category_customers = (
    (electronics_set & clothing_set)
    | (electronics_set & home_essentials_set)
    | (clothing_set & home_essentials_set)
)

print("\nCustomers who purchased both electronics and clothing:")

for customer in sorted(electronics_and_clothing):
    print("-", customer)

print(
    "Number of customers:",
    len(electronics_and_clothing)
)

print("\nCustomers who purchased from multiple categories:")

for customer in sorted(multiple_category_customers):
    print("-", customer)

print(
    "Number of customers:",
    len(multiple_category_customers)
)

# Count how many times each product was purchased
product_purchase_counts = {}

for customer, product, price, category in orders:
    product_purchase_counts[product] = (
        product_purchase_counts.get(product, 0) + 1
    )

print("\nProduct purchase frequency:")

sorted_product_counts = sorted(
    product_purchase_counts.items(),
    key=lambda product_item: product_item[1],
    reverse=True
)

for product, purchase_count in sorted_product_counts:
    print(product, ":", purchase_count)

highest_purchase_count = max(product_purchase_counts.values())

most_purchased_products = [
    product
    for product, purchase_count in product_purchase_counts.items()
    if purchase_count == highest_purchase_count
]

print("\nMost frequently purchased product or products:")

for product in most_purchased_products:
    print(
        "-",
        product,
        ":",
        highest_purchase_count,
        "purchases"
    )

# Display a summary of each customer's spending and classification
print("\nCustomer summary:")
print("-" * 55)

for customer in customer_names:
    total = customer_totals[customer]
    classification = customer_classifications[customer]

    print(
        f"{customer:<10} | "
        f"${total:>7.2f} | "
        f"{classification}"
    )

print("-" * 55)

# Extract high-value customers
high_value_customers = [
    customer
    for customer, classification in customer_classifications.items()
    if classification == "High-value buyer"
]

# Identify the category or categories with the highest revenue
highest_category_revenue = max(category_revenue.values())

top_revenue_categories = [
    category
    for category, revenue in category_revenue.items()
    if revenue == highest_category_revenue
]

top_customer, top_customer_total = top_three_customers[0]

# Display key business insights
print("\nKey business insights:")
print("-" * 70)

print(
    "Highest-revenue category:",
    ", ".join(top_revenue_categories),
    f"with ${highest_category_revenue:.2f}"
)

print(
    "Highest-spending customer:",
    top_customer,
    f"with ${top_customer_total:.2f}"
)

print(
    "High-value customers:",
    ", ".join(high_value_customers)
)

print(
    "Most frequently purchased product:",
    ", ".join(most_purchased_products),
    f"with {highest_purchase_count} purchases"
)

print(
    "Customers who purchased from multiple categories:",
    len(multiple_category_customers)
)

print("-" * 70)

print("\nDataset summary:")
print("Number of customers:", len(customer_names))
print("Number of orders:", len(orders))
print("Number of categories:", len(unique_categories))
print("Number of unique products:", len(unique_products))
print("First order:", orders[0])

# Build the final text report
report_lines = []

report_lines.append("=" * 70)
report_lines.append("CUSTOMER ORDER ANALYZER REPORT")
report_lines.append("=" * 70)

report_lines.append("")
report_lines.append("DATASET SUMMARY")
report_lines.append("-" * 70)
report_lines.append(f"Number of customers: {len(customer_names)}")
report_lines.append(f"Number of orders: {len(orders)}")
report_lines.append(f"Number of categories: {len(unique_categories)}")
report_lines.append(f"Number of unique products: {len(unique_products)}")
report_lines.append(f"Total revenue: ${total_revenue:.2f}")

report_lines.append("")
report_lines.append("CUSTOMER SUMMARY")
report_lines.append("-" * 70)

for customer in customer_names:
    total = customer_totals[customer]
    classification = customer_classifications[customer]

    report_lines.append(
        f"{customer:<10} | "
        f"${total:>7.2f} | "
        f"{classification}"
    )

report_lines.append("")
report_lines.append("REVENUE BY CATEGORY")
report_lines.append("-" * 70)

for category in sorted(category_revenue):
    revenue = category_revenue[category]

    report_lines.append(
        f"{category:<20} | ${revenue:>7.2f}"
    )

report_lines.append("")
report_lines.append("TOP THREE HIGHEST-SPENDING CUSTOMERS")
report_lines.append("-" * 70)

position = 1

for customer, total in top_three_customers:
    report_lines.append(
        f"{position}. {customer:<10} | ${total:.2f}"
    )
    position += 1

report_lines.append("")
report_lines.append("CUSTOMERS BY CATEGORY")
report_lines.append("-" * 70)

for category, customers in category_customers.items():
    customer_list = ", ".join(customers)

    report_lines.append(
        f"{category}: {customer_list}"
    )

report_lines.append("")
report_lines.append("PRODUCT PURCHASE FREQUENCY")
report_lines.append("-" * 70)

for product, purchase_count in sorted_product_counts:
    report_lines.append(
        f"{product:<20} | {purchase_count} purchase(s)"
    )

report_lines.append("")
report_lines.append("SET ANALYSIS")
report_lines.append("-" * 70)

report_lines.append(
    "Customers who purchased both Electronics and Clothing: "
    + ", ".join(sorted(electronics_and_clothing))
)

report_lines.append(
    "Customers who purchased from multiple categories: "
    + ", ".join(sorted(multiple_category_customers))
)

report_lines.append("")
report_lines.append("KEY BUSINESS INSIGHTS")
report_lines.append("-" * 70)

report_lines.append(
    "Highest-revenue category: "
    + ", ".join(top_revenue_categories)
    + f" with ${highest_category_revenue:.2f}"
)

report_lines.append(
    f"Highest-spending customer: "
    f"{top_customer} with ${top_customer_total:.2f}"
)

report_lines.append(
    "High-value customers: "
    + ", ".join(high_value_customers)
)

report_lines.append(
    "Most frequently purchased product: "
    + ", ".join(most_purchased_products)
    + f" with {highest_purchase_count} purchases"
)

report_lines.append(
    "Number of customers who purchased from multiple categories: "
    + str(len(multiple_category_customers))
)

report_lines.append("")
report_lines.append("=" * 70)
report_lines.append("END OF REPORT")
report_lines.append("=" * 70)

# Save the final report
report_file_path = "version_1_beginner/output/customer_report.txt"

with open(report_file_path, "w", encoding="utf-8") as report_file:
    report_file.write("\n".join(report_lines))

print("\nFinal report created successfully:")
print(report_file_path)

# Validate the main analysis results
assert len(customer_names) == 8
assert len(orders) == 19
assert len(unique_categories) == 3
assert len(unique_products) == 14

assert customer_totals["Alice"] == 150.00
assert customer_totals["Bob"] == 70.00
assert customer_totals["Carlos"] == 25.00

assert customer_classifications["Alice"] == "High-value buyer"
assert customer_classifications["Bob"] == "Moderate buyer"
assert customer_classifications["Carlos"] == "Low-value buyer"

assert category_revenue["Electronics"] == 245.00
assert category_revenue["Clothing"] == 235.00
assert category_revenue["Home Essentials"] == 187.00
assert total_revenue == 667.00

assert top_three_customers == [
    ("Alice", 150.00),
    ("Grace", 125.00),
    ("Diana", 120.00),
]

assert most_purchased_products == ["T-Shirt"]
assert highest_purchase_count == 3

print("\nAll validation checks passed successfully.")