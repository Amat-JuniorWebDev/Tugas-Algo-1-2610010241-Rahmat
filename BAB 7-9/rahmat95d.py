nama = ["andi", "Budi", "cici", "Dedi", "Eko", "fani"]
huruf_besar = [n for n in nama if n[0].isupper()]
panjang_min4 = [n for n in nama if len(n) >= 4]
title_case = [n.title() for n in nama]
print(f"Huruf besar awal    : {huruf_besar}")
print(f"Panjang ≥4 huruf    : {panjang_min4}")
print(f"Title case          : {title_case}")