number = [2, 5, 2, 8, 5, 9, 1]
unique = []
for num in number:
    if num not in unique:
        unique.append(num)
print(unique)