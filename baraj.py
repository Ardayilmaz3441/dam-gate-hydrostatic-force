"""MAT111 - Düşey dikdörtgen kapağın hidrostatik yükü (SI)."""
from math import isfinite, isclose

RHO, G = 1000.0, 9.81      # kg/m³ ve m/s²


def hesapla(b, H, h, n=100):
    """Genişlik, yükseklik, su kotu (m) ve şerit sayısı."""
    if not all(isfinite(x) for x in (b, H, h)):
        raise ValueError("Boyutlar sonlu olmalı.")
    if b <= 0 or H <= 0 or h < 0:
        raise ValueError("b ve H pozitif, h negatif olmamalı.")
    if type(n) is not int or n < 1:
        raise ValueError("Şerit sayısı pozitif tam sayı olmalı.")
    if h == 0:
        return 0., None, 0., None

    # Analitik kuvvet ve tabandan ölçülen basınç merkezi
    a = min(H, h)
    F = RHO * G * b * a * (h - a / 2)
    z = a * (3 * h - 2 * a) / (3 * (2 * h - a))

    # Orta nokta yöntemi: kuvvet ve tabana göre moment
    dz = a / n
    toplam = moment = 0.
    for i in range(n):
        zi = (i + 0.5) * dz
        dF = RHO * G * (h - zi) * b * dz
        toplam += dF
        moment += zi * dF
    return F, z, toplam, moment / toplam
 

def goster(b, H, h, n):
    F, z, Fn, zn = hesapla(b, H, h, n)
    print(f"b={b} m, H={H} m, h={h} m, n={n}")
    print(f"F={F/1000:.6f} kN, Fn={Fn/1000:.6f} kN")
    if z is None:
        print("Kuru kapak: basınç merkezi tanımsız.")
    else:
        print(f"z={z:.6f} m, zn={zn:.6f} m")
        print(f"Konum hatası={abs(zn-z)*1000:.6f} mm")


if __name__ == "__main__":
    # Örnekler ve yakınsama deneyi
    for h in (0, 3, 6, 8):
        goster(4, 6, h, 100)
    for n in (2, 4, 10, 20):
        goster(4, 6, 6, n)
    assert isclose(hesapla(4, 6, 6)[0], 706320)
    assert isclose(hesapla(4, 6, 8)[1], 2.4)

    # İsteğe bağlı kullanıcı girdisi
    try:
         veri = input("b H h n (çıkmak için Enter): ").split()
         if veri:
              b, H, h, n = veri
              goster(float(b), float(H), float(h), int(n))
    except ValueError as hata:
         print("Geçersiz giriş:", hata)
    except EOFError:
         pass
