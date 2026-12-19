# Store the harvest in kg from the fields
field_1 = 120
field_2 = 60
field_3 = 90
field_4 = 30
field_5 = 150

# Calculate the total and the average harvest
total = field_1 + field_2 + field_3 + field_4 + field_5
average = total / 5
print(f"Total Harvest : {total}kgs")
print(f"Average Harvest : {average}kgs")
print()

# Price per kg is 30/- , calculate the total earnings
price_per_kg = 30
earnings = total * price_per_kg
print(f"Total earnings : ₹{earnings}")
print()

# Floor division(//) & Modules(%)
bags = total // 25
left_over = total % 25
print(f"Bags fully packed : {bags}")
print(f"Left over grains in kgs : {left_over}")
print()

#Compare this year's harvest with the last year's harvest
last_year = 500
print(f"Last year's harvest is {last_year}kgs")
print(f"Better than last year's harvest : {total > last_year}")
print(f"Same as last year's harvest : {total == last_year}")
print(f"Last year's harvest is better : {total < last_year}")
print(f"Atleast some is better then last year's harvest : {total >= last_year}")
print(f"Need some more to achieve last year's harvest : {total <= last_year}")
print()

# A bonus field adds 30kgs to the field
total += 30
print(f"After bonus harvest : {total}kgs")
print()

# Subtract 15kgs saved for the next harvest
total -= 15
print(f"After saving 15kgs of seeds for the next harvest : {total}kgs")
print()

# Final bags count after all adjustments
total //= 25
print(f"Final bags packed after all adjustment : {total}kgs")
print()



