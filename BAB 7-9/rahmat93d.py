mhs = [("Andi", 85, "A"), ("Budi", 72, "B"), ("Cici", 91, "A"), ("Dedi", 68, "C")]
print(f"{'Peringkat':<11}{'Nama':<8}{'Nilai':>7}{'Huruf':>7}")
print("-" * 33)
for i, (nama, nilai, huruf) in enumerate(sorted(mhs, key=lambda x: -x[1]), 1):
    print(f" {i:<9}{nama:<8}{nilai:>7}{huruf:>7}")