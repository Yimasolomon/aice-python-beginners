unit_price_ngn = 2500
quantity_bought = 5
discount_ngn = 1500
budget_ngn = 12000
box_capacity = 2
growth_factor = 2
months = 3

subtotal = unit_price_ngn * quantity_bought
final_total = subtotal - discount_ngn
total_with_delivery = final_total + 1000
average_per_item = final_total  / quantity_bought
full_boxes = quantity_bought // box_capacity
leftover_items = quantity_bought % box_capacity
projected_orders = growth_factor ** months

print(f"Subtotal (*): {subtotal}")
print(f"Total after discount (-): {final_total}")
print(f"Total with delivery (+): {total_with_delivery}")
print(f"Average cost per item (/): {average_per_item}")
print(f"Full boxes packed (//): {full_boxes}")
print(f"Leftover items (%): {leftover_items}")
print(f"Projected orders after 3 months (**): {projected_orders}")
