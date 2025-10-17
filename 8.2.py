import random
M = int(input("Введіть кількість слів : "))
N = int(input("Введіть кількість букв у слові : "))
a = "абвгґдеєжзийіїклмнопрстуфхцчшщьюя"
x = []
for i in range(M):
    w = ''.join(random.choice(a) for _ in range(N))
    x.append(w)
print(' '.join(x))
