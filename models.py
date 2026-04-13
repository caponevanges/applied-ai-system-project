from customer import Customer
from fooditem import FoodItem
from menu import Menu
from transaction import Transaction
from recommendation_engine import RecommendationEngine

engine = RecommendationEngine(menu)

suggestions = engine.suggestItems(customer)

print("Suggestions:", [item.name for item in suggestions])

# Create menu
menu = Menu()
burger = FoodItem("Spicy Burger", 10.99, "Main", 5)
soda = FoodItem("Large Soda", 2.99, "Drinks", 4)
menu.addItem(burger)
menu.addItem(soda)

# Create customer
customer = Customer("John Doe")

# Create transaction
transaction = Transaction([burger, soda])
customer.addTransaction(transaction)

print(f"Total cost: {transaction.totalCost}")
print(f"Customer verified: {customer.verify()}")

# Filter menu
drinks = menu.filterByCategory("Drinks")
print(f"Drinks: {[d.name for d in drinks]}")