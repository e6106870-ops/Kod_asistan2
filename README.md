rol = input("Rolünüzü girin: ").lower()
derece = int(input("Güvenlik derecenizi girin: "))

if rol == "yonetici":
    print("Erişim izni. Hoş Geldiniz Sayın Yönetici.")

elif rol == "personel":
    if derece >= 3:
        print("Erişim izni verildi. Laboratuvar alanına girebilirsiniz.")
    else:
        print("Erişim engellendi. Yetersiz güvenlik derecesi!")

else:
    print("Hatalı rol tanımlaması! Güvenlik protokolü devreye girdi.")
