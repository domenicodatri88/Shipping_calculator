# Shipping_calculator
shipping_calculator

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
