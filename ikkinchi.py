sonlar = [12, 45, 7, 45, 23, 89, 89]

tartiblangan = sorted(set(sonlar))
if len(tartiblangan) >= 2:
    print("sort/sorted usuli:", tartiblangan[-2])
else:
    print("Ikkinchi katta son yo'q")


eng_katta = None
ikkinchi_katta = None

for s in sonlar:
    if eng_katta is None or s > eng_katta:
        if eng_katta is not None and s != eng_katta:
            ikkinchi_katta = eng_katta
        eng_katta = s
    elif s != eng_katta and (ikkinchi_katta is None or s > ikkinchi_katta):
        ikkinchi_katta = s

print("for usuli:", ikkinchi_katta)
