total_notebooks = 53
study_groups = 6

notebooks_per_group = total_notebooks // study_groups
leftover_notebooks = total_notebooks % study_groups

print("--- Notebook Distribution ---")
print(f"Total notebooks: {total_notebooks}")
print(f"Study groups: {study_groups}")
print(f"Complete share per group (//): {notebooks_per_group}")
print(f"Leftover notebooks (%): {leftover_notebooks}")

print("\n--- Even or Odd Checks ---")
if total_notebooks % 2 == 0:
    print(f"{total_notebooks} total notebooks: Even")
else:
    print(f"{total_notebooks} total notebooks: Odd")

if leftover_notebooks % 2 == 0:
    print(f"{leftover_notebooks} leftover notebooks: Even")
else:
    print(f"{leftover_notebooks} leftover notebooks: Odd")

