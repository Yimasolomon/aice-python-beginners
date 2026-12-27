raw_full_name = "   MpAsEuTeR   YiMa  "
raw_email = "  mpase.yima@Example.COM  "
raw_phone = "  +234 (803) 456-0194  "

clean_full_name = " ".join(raw_full_name.strip().title().split())
clean_email = raw_email.strip().lower()
clean_phone = (
    raw_phone.strip()
    .replace(" ", "")
    .replace("(", "")
    .replace(")", "")
    .replace("-", "")
)

has_valid_email = "@" in clean_email and "." in clean_email
has_valid_phone_length = len(clean_phone) == 14

print("--- Cleaned Registration Profile ---")
print(f"Name: {clean_full_name}")
print(f"Email: {clean_email}")
print(f"Phone: {clean_phone}")
print(f"Valid email format: {has_valid_email}")
print(f"Valid phone length (14 chars with +234): {has_valid_phone_length}")

