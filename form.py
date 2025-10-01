from pyscript import document

# Save original form HTML when page loads
original_form_html = document.getElementById("orderContainer").innerHTML

# Prices dictionary
prices = {
    "Adobo": 50,
    "Utan Bisaya": 80,
    "Lechon Kawali": 215,
    "Pancit-bihon": 130, 
    "Kare-Kare": 215
}

def update_total(e):
    food_select = document.getElementById("food").value
    quantity = document.getElementById("quantity").value

    price = prices.get(food_select, 0)
    total = 0
    try:
        if quantity:
            total = price * int(quantity)
    except ValueError:
        total = 0

    document.getElementById("totalBox").innerText = f"Total: ₱{total}"

def submit_order(e):
    e.preventDefault()

    name = document.getElementById("name").value
    address = document.getElementById("address").value
    contact = document.getElementById("contact").value
    food = document.getElementById("food").value
    quantity = document.getElementById("quantity").value
    total = document.getElementById("totalBox").innerText

    document.getElementById("orderContainer").innerHTML = f"""
    <h2> Thank you, {name}!</h2>
    <p>Your order has been placed.</p>
    <p><b>Address:</b> {address}</p>
    <p><b>Contact:</b> {contact}</p>
    <p><b>Order:</b> {quantity} x {food}</p>
    <p><b>{total}</b></p>
    <br>
    <button id="resetBtn" py-click="reset_form">Order Again</button>
    """

def reset_form(e):
    # Restore original form HTML
    document.getElementById("orderContainer").innerHTML = original_form_html
