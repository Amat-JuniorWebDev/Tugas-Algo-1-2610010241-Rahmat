kuadrat = [i ** 2 for i in range(1, 11)]
print(f"Kuadrat 1-10: {kuadrat}")
genap = [i for i in range(1, 21) if i % 2 == 0]
print(f"Genap 1-20  : {genap}")
nilai = [85, 72, 91, 55, 68]
huruf = ["A" if n >= 85 else "B" if n >= 75 else "C" if n >= 65 else "E" for n in nilai]
print(f"Nilai → Huruf: {list(zip(nilai, huruf))}")