data = [78, 85, 92, 67, 88, 75, 81]
print(f"Data        : {data}")
print(f"Maks        : {max(data)}")
print(f"Min         : {min(data)}")
print(f"Rata-rata   : {sum(data) / len(data):.2f}")
print(f"Median      : {sorted(data)[len(data) // 2]}")
print(f"Range       : {max(data) - min(data)}")