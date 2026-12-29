sepet_tutari = float(input("Sepet tutarı: "))
kullanici_yasi = int(input("Yaşınız: "))
kupon_kod_aktif_mi = True

indirim_onaylandi_mi = kupon_kod_aktif_mi and (kullanici_yasi >= 18 or sepet_tutari > 500)

if indirim_onaylandi_mi:
    indirim_miktari = sepet_tutari * 0.10
    odenecek_tutar = sepet_tutari - indirim_miktari
    print("Kampanya şartları sağlandı.")
    print(f"İndirim: {indirim_miktari:.2f} TL")
    print(f"Ödenecek: {odenecek_tutar:.2f} TL")
else:
    print("Kampanya şartları sağlanamadı.")
    print(f"Ödenecek: {sepet_tutari:.2f} TL")
