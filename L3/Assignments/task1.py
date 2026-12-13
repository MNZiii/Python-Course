text = input("Enter a string: ")

print("Only digits:", text.isdigit())
print("Only letters:", text.isalpha())
print("Alphanumeric:", text.isalnum())
print("Uppercase:", text.isupper())
print("Length > 8:", len(text) > 8)
