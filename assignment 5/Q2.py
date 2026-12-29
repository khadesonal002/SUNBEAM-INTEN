# * Create a dictionary containing product names and quantities.
# * Allow the user to purchase products.
# * Reduce the available quantity.
# * Display products that are out of stock.

def product_in():
    product = { 
        "pen":20,
        "Book":8,
        "Pencile":12,
        "Notebook":5,
    }

    print(f"product with quantity:{product}")
    p = str(input("Enter name of product:"))
    q = int(input("Enter quantity:"))

    product [p] = product [p]-q

    print(f"products with quantity after purchasing {p}:{product}")

product_in()