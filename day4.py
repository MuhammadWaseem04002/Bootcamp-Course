# Write check_password(pw) that returns Weak, Medium or Strong
# Weak: shorter than 8 characters
# Strong: 8+ characters with a digit AND an uppercase letter
# Medium: anything else
# Bonus: also require a special character like ! or @


def check_password(pw):
    if len(pw)<8:
        return "Weak"
    elif len(pw)>8:
        has_digit=False
        has_upper=False
        special_character='@#$%^&*'
        for ch in pw:
            if ch.idigit():
                print("Hi")