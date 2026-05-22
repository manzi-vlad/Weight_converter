weight = input("Enter the weight: ")
unit = input("Enter the unit (LB or KG):").upper()

if unit == "LB":
    weight_in_kg = float(weight) * 0.453592
    print(f"this weight is equal to {weight_in_kg}KG")
elif unit == "KG":
    weight_in_lb = float(weight)/ 0.453592
    print(f"this weight is equal to {weight_in_lb}LB")

else:
    print("Invalid input. Please enter either LB or KG as the unit.")    