import math

weekly_sales_ngn = [4850.50, 62300.00, 54120.75, 79850.25, 68400.00]

total_sales = sum(weekly_sales_ngn)
highest_day = max(weekly_sales_ngn)
lowest_day = min(weekly_sales_ngn)
average_sales = total_sales / len(weekly_sales_ngn)
rounded_up_target = math.ceil(average_sales)

print("--- Weekly Sales Report ---")
print(f"Total sales: {total_sales:,.2f}")
print(f"Highest single day: {highest_day:,.2f}")
print(f"Lowest single day: {lowest_day:,.2f}")
print(f"Daily average: {average_sales:,.2f}")
print(f"Next whol-naira daily target (math.ceil): {rounded_up_target:,}")

