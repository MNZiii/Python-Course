a = [10, 20, 30]
b = [40, 50]

a.append(b)
print("Using append:", a)
print("Length:", len(a))

a = [10, 20, 30]

a.extend(b)
print("Using extend:", a)
print("Length:", len(a))
