without_parentheses = 10 + 5 * 2
with_parentheses = (10 + 5) * 2

print("--- Operator Precedence ---")
print(f"10 + 5 * 2 = {without_parentheses}")
print(f"(10 + 5) * 2 = {with_parentheses}")

player_score = 50
print(f"\n--- Score Tracker ---")
print(f"Starting score: {player_score}")

player_score += 25
print(f"After quiz bonus (+= 25): {player_score}")

player_score -=15
print(f"After late penalty (-= 15): {player_score}")

player_score *= 2
print(f"After double-points round (*= 2): {player_score}")

