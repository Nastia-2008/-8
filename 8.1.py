t = input("Введіть рядок слів, розділених комами і/або пробілами: ")
t = t.replace(',', ' ')
x = t.split()
if not x:
    print("Рядок не містить слів.")
else:
    y = [len(word) for word in x]
    min = min(y)
    max = max(y)
    print(f"Найменша довжина слова: {min} букви")
    print(f"Найбільша довжина слова: {max} букви")
