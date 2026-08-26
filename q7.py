cart = {
    101: {"name": "Laptop", "price": 1000, "quantity": 1},
    102: {"name": "Mouse", "price": 25, "quantity": 2}
}

def add_product(item_id, name, price, quantity):
    if item_id in cart:
        cart[item_id]["quantity"] += quantity
        print(f"Updated quantity for {name}.")
    else:
        cart[item_id] = {"name": name, "price": price, "quantity": quantity}
        print(f"Added {name} to cart.")

def remove_product(item_id):
    if item_id in cart:
        removed = cart.pop(item_id)
        print(f"Removed {removed['name']} from cart.")
    else:
        print("Product not found in cart.")

def modify_quantity(item_id, new_quantity):
    if item_id in cart:
        if new_quantity > 0:
            cart[item_id]["quantity"] = new_quantity
            print("Quantity updated successfully.")
        else:
            remove_product(item_id)
    else:
        print("Product not found in cart.")

def calculate_total():
    total = sum(item["price"] * item["quantity"] for item in cart.values())
    return total

add_product(103, "Keyboard", 50, 1)
add_product(102, "Mouse", 25, 1)
modify_quantity(101, 2)
print("Cart Total:", calculate_total())