# Courier Shipment Cost Estimator
# OBJECTIVE: Calculate a shipping quote based on weight, zone, and add-on services.
# SPECIFICATIONS AND RULES
# Ask for weight in kg and destination zone: domestic, eu, or international.
# The zone must match one of the three options exactly, ignoring case.
# Select the base price based on the first weight threshold that contains the weight:
# up to 1 kg = €6.00; over 1 kg up to 5 kg = €11.00; over 5 kg up to 20 kg = €24.00.
# Reject weights less than or equal to zero and greater than 20 kg.
# Apply the zone multiplier: domestic 1.0; eu 1.4; international 2.1.
# Ask whether express service is requested (yes/no). If yes, add 35% to the price
# already multiplied by the zone.
# Ask whether the package is fragile and whether it requires cold-chain (yes/no).
# Add €4.50 for fragile and €18.00 for cold-chain.
# For this exercise, all service combinations are allowed. Calculate and display
# separately the base price, multiplier, surcharges, and final total, with two decimal places.


BASE_PRICES = [(1, 6.00), (5, 11.00), (20, 24.00)]
ZONE_MULTIPLIER = {'domestic': 1.0, 'eu': 1.4, 'international': 2.1}
EXPRESS_RATE = 0.35
FRAGILE_FEE = 4.50
COLD_CHAIN_FEE = 18.00


def weight_of_package():
    while True:
        raw_weight = input("Please insert your package weight in Kgs here. ").replace(",",".")
        try:
            weight = float(raw_weight)
            if weight <= 0:
                print("You MUST insert a weight greater than 0 Kgs")
            elif weight > 20:
                print("Sorry, we cannot ship packages heavier than 20 kgs")
            else:
                return weight
        except ValueError:
            print("You MUST insert a valid number")

def destination_of_package():
    while True:
        raw_zone = input("Where do you want to ship your package? Type Domestic, EU or international ").lower().strip()
        try:
            if raw_zone in ("domestic", "eu", "international"):
                zone = raw_zone
                return zone
            else:
                print("You have to type the correct destination")
        except ValueError:
            print("You have to type the correct destination")

def base_fare_calculation(weight, zone_of_shipping, BASE_PRICES, ZONE_MULTIPLIER):
    raw_base_fare = BASE_PRICES[-1][1]
    for max_weight, price in BASE_PRICES:
        if weight <= max_weight:
            raw_base_fare = price
            break

    base_fare = round(raw_base_fare * ZONE_MULTIPLIER[zone_of_shipping], 2)
    return base_fare

def express_shipping(EXPRESS_RATE, base_fare):
    while True:
        raw_express = input(f"Would you like express shipping? It costs {EXPRESS_RATE*100}% more. Please type Y or N ").lower().strip()
        if raw_express == "y":
            print("You picked express shipping")
            express_fare = round(base_fare + base_fare*EXPRESS_RATE, 2)
            return express_fare
        elif raw_express == "n":
            print("You choose to not use express shipping")
            express_fare = base_fare
            return express_fare
        else:
            print("You MUST pick Y or N")

def cold_chain_and_fragile_shipping(express_fare, FRAGILE_FEE, COLD_CHAIN_FEE):
    while True:
        raw_cold = input(f"Do you need cold shipping? It costs ${COLD_CHAIN_FEE} more. "
                         f"Type Y or N ").lower().strip()
        if raw_cold == "y":
            print("You chose to use cold chain")
            cold_fare = express_fare + COLD_CHAIN_FEE
            break
        elif raw_cold == "n":
            print("You chose NOT to use cold chain")
            cold_fare = express_fare
            break
        else:
            print("You MUST choose wheter or not use COLD CHAIN")

    while True:
        raw_fragile = input(f"Do you need special adjustment for fragile shpping?"
                            f"It costs ${FRAGILE_FEE} more. Type Y or N. ").lower().strip()
        if raw_fragile == "y":
            fragile_fare = cold_fare + FRAGILE_FEE
            break
        elif raw_fragile == "n":
            fragile_fare = cold_fare
            break
        else:
            print("You MUST choose wheter or not use FRAGILE SHIPPING")

    final_fare = round(fragile_fare, 2)
    return final_fare

post_office_open = True
while post_office_open:
    weight = weight_of_package()
    print(f"Your package weighs {weight} kgs")
    zone_of_shipping = destination_of_package()
    print(f"You are shipping to a {zone_of_shipping} destination")
    base_fare = base_fare_calculation(weight, zone_of_shipping, BASE_PRICES, ZONE_MULTIPLIER)
    print(f"Your base fare is ${base_fare}")
    express_fare = express_shipping(EXPRESS_RATE, base_fare)
    print(f"Your new grand total is ${express_fare}")
    final_fare = cold_chain_and_fragile_shipping(express_fare, FRAGILE_FEE, COLD_CHAIN_FEE)
    print(f"Your final due amount is ${final_fare}. Please pay at the cashier.")

    while True:
        more_packages = input("Do you whis to ship more packages? Type Y or N. ").lower().strip()
        if more_packages == "n":
            print("Thank you and goodbye!")
            post_office_open = False
            break
        elif more_packages == "y":
            print("Great go ahead!")
            break
        else:
            print("You have to type yes or no")

