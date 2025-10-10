def read_int(per):
    while True:
        try:
            return int(input(per))
        except ValueError:
            print("пиши целое число")

a = read_int("первое целое число: ")
b = read_int("второе целое число: ")
print("Написал:", a, b)
summ = a - b
prod = a * b
print(f"результат разность: {summ}")
print(f"результат умножения: {prod}")
