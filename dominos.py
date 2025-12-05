import sqlite3

menu_items = {
    "Veg": {
        "Margherita Pizza": 99,
        "Cheese n Corn Pizza": 169,
        "Peppy Paneer Pizza": 229,
        "Paneer Makhani Pizza": 249,
        "Veg Extravaganza Pizza": 299,
        "Farmhouse Pizza": 289,
        "Veggie Paradise Pizza": 259,
        "Spinach and Feta Pizza": 239,
        "Mushroom and Cheese Pizza": 249,
        "Paneer Tikka Pizza": 269,
        "Classic Veggie Pizza": 199,
        "Tandoori Paneer Pizza": 279,
        "Mexican Green Wave Pizza": 299,
        "Cheesy Burst Veg Pizza": 319,
        "Veggie Supreme Pizza": 289,
        "Mediterranean Veggie Pizza": 259,
        "Zesty Veggie Pizza": 249,
        "Pesto Veggie Pizza": 269,
        "Caprese Pizza": 239,
        "Garlic Veggie Pizza": 229,
        "Truffle Mushroom Pizza": 299,
        "Veg Burger": 149,
        "Veg Pasta": 179,
        "Cheese Garlic Bread": 129,
        "Veggie Wrap": 159,
        "Corn Cheese Balls": 169,
        "Paneer Puff": 149,
        "Choco Lava Cake": 139,
        "Brownie Fantasy": 159,
        "Stuffed Garlic Bread": 179
    },
    "Non-Veg": {
        "Chicken Golden Delight Pizza": 249,
        "Non Veg Supreme Pizza": 319,
        "Chicken Dominator Pizza": 319,
        "Pepper Barbecue Chicken Pizza": 229,
        "Chicken Tikka Pizza": 289,
        "Chicken Fiesta Pizza": 299,
        "Barbecue Chicken Pizza": 319,
        "Meatza Pizza": 349,
        "Chicken and Mushroom Pizza": 279,
        "Tandoori Chicken Pizza": 299,
        "Spicy Chicken Pizza": 289,
        "Chicken Pepperoni Pizza": 319,
        "Chicken Sausage Pizza": 299,
        "BBQ Chicken and Bacon Pizza": 349,
        "Chicken Supreme Pizza": 329,
        "Chicken Alfredo Pizza": 319,
        "Buffalo Chicken Pizza": 299,
        "Chicken and Veggie Pizza": 279,
        "Cajun Chicken Pizza": 329,
        "Sriracha Chicken Pizza": 289,
        "Chicken Burger": 179,
        "Chicken Wings": 199,
        "Chicken Wrap": 189,
        "Grilled Chicken Sandwich": 199,
        "Spicy Chicken Strips": 219,
        "Chicken Nuggets": 189,
        "Fish Fingers": 249,
        "Mutton Kebab Pizza": 359,
        "Prawn Delight Pizza": 369
    }
}

class Dominos:
    def __init__(self):
        self.conn = sqlite3.connect('Dominos.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, email TEXT, password TEXT)")
        self.conn.commit()
        self.order = {}

    def signup(self):
        print("Signup Page")
        username = input("Enter Username: ")
        email = input("Enter Email: ")
        password = input("Enter Password: ")
        self.cursor.execute("INSERT INTO users VALUES (?, ?, ?)", (username, email, password))
        self.conn.commit()
        print("Account created successfully!")

    def login(self):
        print("Login Page")
        username = input("Enter Username: ")
        password = input("Enter Password: ")
        self.cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        if self.cursor.fetchone():
            print("Login successful!")
            return True
        print("Invalid credentials!")
        return False

    def display_menu(self):
        print("Menu:")
        self.item_map = {}
        item_number = 1
        for category, items in menu_items.items():
            print(category + " Items:")
            for item, price in items.items():
                print(f"{item_number}. {item} - Rs.{price}")
                self.item_map[item_number] = (item, price)
                item_number += 1

    def order_food(self):
        self.display_menu()
        while True:
            choice = input("Enter item number to order (or 'done' to finish): ")
            if choice == 'done':
                break
            if choice.isdigit():
                item_number = int(choice)
                if item_number in self.item_map:
                    item, price = self.item_map[item_number]
                    self.order[item] = price
            
    def view_cart(self):
        print("Your Cart:")
        for item, price in self.order.items():
            print(f"{item} - Rs.{price}")

    def disp_bill(self):
        total = sum(self.order.values())
        print(f"Total Bill: Rs.{total}")

if __name__ == "__main__":
    dominos = Dominos()
    while True:
        choice = input("(1) Sign Up, (2) Log In, or 'exit' to quit: ")
        if choice == '1':
            dominos.signup()
        elif choice == '2':
            if dominos.login():
                dominos.order_food()
                dominos.view_cart()
                dominos.disp_bill()
        elif choice == 'exit':
            break
        
