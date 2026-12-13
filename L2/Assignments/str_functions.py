
# 1. upper() - bozorg kardan hame horof
name = 'maryam'
print(name.upper())  # MARYAM

# 2. lower() - koochak kardan hame horof
name = 'MARYAM'
print(name.lower())  # maryam

# 3. title() - bozorg kardan aval har kalame
name = 'maryam norouzi'
print(name.title())  # Maryam Norouzi

# 4. capitalize() - bozorg kardan harfe aval jomle
sentence = 'hello world'
print(sentence.capitalize())  # Hello world

# 5. replace() - jaygozin kardan
name = 'maryam'
print(name.replace('m', 'a'))  # aaryaa

# 6. strip() - hazf fasele az aval va akhar
name = '  maryam  '
print(name.strip())  # maryam

# 7. count() - tedad tekrar yek harf
name = 'maryam'
print(name.count('a'))  # 2

# 8. find() - peyda kardan mogheiyat harf
name = 'maryam'
print(name.find('r'))  # 2

# 9. islower() - check kardan koochak boodan horof
name = 'maryam'
print(name.islower())  # True

# 10. isupper() - check kardan bozorg boodan horof
name = 'MARYAM'
print(name.isupper())  # True

# 11. isdigit() - check kardan adadi boodan
number = '12345'
print(number.isdigit())  # True

# 12. istitle() - check kardan title boodan
name = 'Maryam Norouzi'
print(name.istitle())  # True
