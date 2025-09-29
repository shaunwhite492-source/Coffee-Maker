MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

money = 0.00

def prompt_choice():
    return input("What would you like? (espresso/latte/cappuccino): ").strip().lower()

def print_report():
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources.get('milk', 0)}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${money:.2f}")


def serve_drink(drink):
    if not has_resources(drink):
        return
    
    if not process_payment(drink):
        return
    
    deduct_resources(drink)
    print(f"Dispensing {drink}...")
    print(f"Here is your {drink}. Enjoy!\n")

def has_resources(drink: str) -> bool:
    for ingredient, required in MENU[drink]["ingredients"].items():
        available = resources.get(ingredient, 0)
        if available < required:
            print(f"Sorry there is not enough {ingredient}.")
            return False
    return True
    
def deduct_resources(drink: str) -> None:
    for ingredient, amount in MENU[drink]["ingredients"].items():
        resources[ingredient] -= amount

def collect_coins() -> int:
    print("Please insert coins:")
    q = int(input("How many quarters? ").strip() or 0)
    d = int(input("How many dimes? ").strip() or 0)
    n = int(input("How many nickels? ").strip() or 0)
    p = int(input("How many pennies? ").strip() or 0)
    return 25*q + 10*d + 5*n + p

def process_payment(drink: str) -> bool:
    global money
    cost_dollars = MENU[drink]["cost"]
    cost_cents = int(round(cost_dollars * 100))

    paid_cents = collect_coins()
    if paid_cents < cost_cents:
        print("Sorry that's not enough money. Money refunded.\n")
        return False
    
    change_cents = paid_cents - cost_cents
    if change_cents:
        print(f"Here is ${change_cents/100:.2f} in change.")
    money += MENU[drink]["cost"]
    return True

def main():
    valid_drinks = set(MENU.keys())

    while True:
        choice = prompt_choice()

        if choice == "off":
            print("Turning off. Bye!")
            break

        if choice == "report":
            print_report()
            continue

        if choice in valid_drinks:
            serve_drink(choice)

        else:
            print("Please choose espresso/latte/cappuccino, or type 'report' or 'off'.\n")

if __name__ == "__main__":
    main()