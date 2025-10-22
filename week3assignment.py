print("=== Pet Grooming Service Calculator ===")
print("Enter service package: bath, trim, or full")
print("Type 'done' when finished selecting services\n")
bath = 15.00 
trim =25.00 
full =40.00 

total = 0.0  

while True:
    package = input("Enter service package: ")

    if package == "done":
        break
    elif package  == "bath":
        total += bath
        print("Price: $15.00")
    elif package  == "trim":
        total += trim
        print("Price: $25.00")
    elif package  == "full":
        total += full
        print("Price: $40.00")
    else:
        print("Invalid input.\n")
        continue

    print(f"Current total: ${total}\n")

print("\n=== Service Summary ===")

subtotal = total
print(f"Subtotal: ${subtotal}")

if subtotal >= 75.00:
    discount = 12.00
else:
    discount = 0.00

final_total = subtotal - discount

print(f"Multi-Pet Discount: -${discount}")
print(f"Final Total: ${final_total}")
print("Thank you for choosing our salon!")