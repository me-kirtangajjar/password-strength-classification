import math
import string

def extract_features(password):
    length = len(password)
    uppercase = sum(1 for c in password if c.isupper())
    lowercase = sum(1 for c in password if c.islower())
    digits = sum(1 for c in password if c.isdigit())
    special = sum(1 for c in password if c in string.punctuation)

    unique_chars = len(set(password))
    if unique_chars == 0:
        entropy = 0
    else:
        entropy = length * math.log2(unique_chars)

    return [length, uppercase, lowercase, digits, special, entropy]
