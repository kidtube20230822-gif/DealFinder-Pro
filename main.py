from excel_export import save_to_excel
from scrapers.amazon import search_amazon
from scrapers.flipkart import search_flipkart
from categories import CATEGORIES
from utils import price_to_number

products = []

print("=" * 70)
print("              DealFinder Pro v2")
print("=" * 70)

print("\n1. Search Specific Product")
print("2. Search One Category")
print("3. Search ALL Categories")
print("4. Exit")

choice = input("\nChoose an option (1-4): ").strip()


# ==========================================================
# OPTION 1 : SEARCH SPECIFIC PRODUCT
# ==========================================================

if choice == "1":

    product_name = input("\nEnter Product Name: ").strip()

    print("\nSearching Amazon...")
    products.extend(search_amazon(product_name, "Custom Search"))

    print("Searching Flipkart...")
    products.extend(search_flipkart(product_name, "Custom Search"))


# ==========================================================
# OPTION 2 : SEARCH SINGLE CATEGORY
# ==========================================================

elif choice == "2":

    print("\nAvailable Categories")
    print("-" * 70)

    for key, value in CATEGORIES.items():
        print(f"{key:>2}. {value['name']}")

    print("-" * 70)

    category = input("\nSelect Category Number: ").strip()

    if category not in CATEGORIES:
        print("Invalid Category")
        exit()

    product_name = CATEGORIES[category]["search"]
    category_name = CATEGORIES[category]["name"]

    print("\nSearching Amazon...")
    products.extend(search_amazon(product_name, category_name))

    print("Searching Flipkart...")
    products.extend(search_flipkart(product_name, category_name))


# ==========================================================
# OPTION 3 : SEARCH ALL CATEGORIES
# ==========================================================

elif choice == "3":

    for category in CATEGORIES.values():

        product_name = category["search"]
        category_name = category["name"]

        print(f"\nSearching {category_name}...")

        print("Amazon...")
        products.extend(search_amazon(product_name, category_name))

        print("Flipkart...")
        products.extend(search_flipkart(product_name, category_name))


# ==========================================================
# EXIT
# ==========================================================

elif choice == "4":

    print("\nThank you for using DealFinder.")
    exit()

else:
    print("Invalid Choice")
    exit()


# ==========================================================
# SORT PRODUCTS
# ==========================================================

products.sort(
    key=lambda x: price_to_number(x["Price"])
)


# ==========================================================
# DISPLAY RESULTS
# ==========================================================

print("\n")
print("=" * 100)
print(f"Found {len(products)} Products")
print("=" * 100)

for index, product in enumerate(products, start=1):

    print(f"\nProduct #{index}")

    print("-" * 100)

    print(f"Category : {product['Category']}")
    print(f"Website  : {product['Website']}")
    print(f"Name     : {product['Name']}")
    print(f"Price    : ₹{product['Price']}")
    print(f"MRP      : {product['MRP']}")
    print(f"Discount : {product['Discount']}")
    print(f"Rating   : {product['Rating']}")
    print(f"Link     : {product['Link']}")

print("\nSaving Excel File...")

save_to_excel(products)

print("\nExcel file created successfully.")

print("\nProject Completed Successfully.")