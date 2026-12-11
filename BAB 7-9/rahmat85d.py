def hitung_pajak(penghasilan):
    pajak = 0
    if penghasilan > 500_000_000:
        pajak += (penghasilan - 500_000_000) * 0.30
        penghasilan = 500_000_000
    if penghasilan > 250_000_000:
        pajak += (penghasilan - 250_000_000) * 0.25
        penghasilan = 250_000_000
    if penghasilan > 50_000_000:
        pajak += (penghasilan - 50_000_000) * 0.15
        penghasilan = 50_000_000
    pajak += penghasilan * 0.05
    return pajak

for p in [30_000_000, 100_000_000, 300_000_000, 600_000_000]:
    pajak = hitung_pajak(p)
    persen = (pajak / p) * 100
    print(f" Penghasilan Rp {p:>12,} → Pajak Rp {pajak:>11,.0f} ({persen:.2f}%)")