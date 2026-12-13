import math


def hedefleri_uret():
    usler = []
    us = 10
    maks = (
        10 * 10 * 10 * 10 * 10 * 10 * 10
        * 10 * 10 * 10 * 10 * 10 * 10 * 10
        * 10 * 10 * 10 * 10 * 10 * 10 * 10
    )
    while us <= maks:
        usler.append(us)
        us = us * 10
    return usler


HEDEF_USLER = hedefleri_uret()
ON_TUR_CARPAN = 10 * 10 * 10 * 10 * 10 * 10 * 10 * 10 * 10 * 10


def on_kuvveti_mi(sayi):
    if sayi <= 0:
        return False
    log_v = math.log10(sayi)
    return abs(log_v - round(log_v)) <= 1e-12


def girdi_coz(metin):
    temiz = metin.strip().lower().replace(",", ".")
    for ayirac in ("**", "^"):
        if ayirac in temiz:
            parca = temiz.split(ayirac)
            if len(parca) == 2:
                taban = float(parca[0].strip())
                us = float(parca[1].strip())
                if taban <= 0:
                    raise ValueError("Pozitif taban gir.")
                if on_kuvveti_mi(us):
                    raise ValueError(f"Us ({us:g}) 10'un kuvveti olamaz!")
                return us * math.log10(taban), f"{taban:g}^{us:g}"
    deger = float(temiz)
    if deger <= 0:
        raise ValueError("Pozitif sayi gir.")
    return math.log10(deger), f"{deger:g}"


def basamak_etiketi(son_log10):
    sinir = (
        10 * 10 * 10 * 10 * 10 * 10 * 10 * 10
        * 10 * 10 * 10 * 10 * 10 * 10 * 10
    )
    if son_log10 < sinir:
        return f"{int(son_log10) + 1:,}"
    return f"~10^{math.log10(son_log10):.2f} basamak"


def us_adi(us):
    isimler = {
        1000000: "1 milyon (10^6)",
        1000000000: "1 milyar (10^9)",
        1000000000000: "1 trilyon (10^12)",
        1000000000000000: "1 katrilyon (10^15)",
        1000000000000000000: "1 kentilyon (10^18)",
    }
    if us in isimler:
        return isimler[us]
    if us > 1000000000000000000:
        return "1 sekstilyon (10^21)"
    return f"10^{int(round(math.log10(us)))}"


def log10_degerlendir(log10_x, tolerans=1e-20):
    son_log10 = log10_x * ON_TUR_CARPAN
    en_yakin_us = None
    en_kucuk_fark = float("inf")
    for h_us in HEDEF_USLER:
        fark = abs(son_log10 - h_us)
        if fark < en_kucuk_fark:
            en_kucuk_fark = fark
            en_yakin_us = h_us
    uygun = en_kucuk_fark <= tolerans
    return uygun, en_yakin_us, en_kucuk_fark, son_log10


def tek_test_log10(
    log10_x, etiket, adimlar=(0.1, 0.01), tolerans=1e-20, kayitlar=None
):
    uygun, yakin_us, fark, son_log10 = log10_degerlendir(
        log10_x, tolerans
    )
    durum = "UYGUN" if uygun else "UYGUN DEGIL"

    print(f"\n=== x = {etiket} ===")
    print(f"10. tur tahmini basamak: {basamak_etiketi(son_log10)}")
    print(f"En yakin hedef: 10^[{us_adi(yakin_us)}] | Fark: {fark:.6g}")
    print(f"Sonuc: {durum}")

    if kayitlar is not None:
        kayitlar.append((etiket, uygun, yakin_us, fark))

    x_sayisal = math.pow(10, log10_x) if log10_x < 250 else None
    if x_sayisal is not None:
        for d in adimlar:
            sag = x_sayisal + d
            sol = x_sayisal - d
            s_uyg, s_us, s_fark, s_log = log10_degerlendir(
                math.log10(sag), tolerans
            )
            s_metin = "UYGUN" if s_uyg else "UYGUN DEGIL"
            print(
                f"  d={d}: x+={sag:g} "
                f"({basamak_etiketi(s_log)} -> {s_metin})",
                end="",
            )
            if kayitlar is not None:
                kayitlar.append((f"{sag:g}", s_uyg, s_us, s_fark))

            if sol > 0:
                l_uyg, l_us, l_fark, l_log = log10_degerlendir(
                    math.log10(sol), tolerans
                )
                l_metin = "UYGUN" if l_uyg else "UYGUN DEGIL"
                print(
                    " | x-="
                    + f"{sol:g} ({basamak_etiketi(l_log)} -> {l_metin})"
                )
                if kayitlar is not None:
                    kayitlar.append((f"{sol:g}", l_uyg, l_us, l_fark))
            else:
                print(" | x- gecersiz (<=0)")


def ozet_yazdir(kayitlar):
    print("\n" + "=" * 60)
    print("GENEL UYGUNLUK OZETI")
    print("=" * 60)
    uygunlar = [k for k in kayitlar if k[1]]
    print(f"Toplam test edilen deger: {len(kayitlar)}")
    print(f"Uygun bulunan deger sayisi: {len(uygunlar)}")
    if uygunlar:
        for et, _, us, fark in uygunlar:
            print(
                f"  - x = {et} | Hedef: 10^[{us_adi(us)}] | Fark: {fark:.6g}"
            )
    else:
        gecerli = [
            k for k in kayitlar if k[2] is not None and not math.isinf(k[3])
        ]
        en_yakin = min(gecerli, key=lambda item: item[3], default=None)
        print("GENEL DURUM: Hicbir deger UYGUN degil.")
        if en_yakin:
            et, _, us, fark = en_yakin
            print(
                f"En yakin deneme: x = {et} "
                f"| Hedef: 10^[{us_adi(us)}] | Fark: {fark:.4f}"
            )


def menu():
    while True:
        print("\nSecenekler:")
        print("1 - Tek sayi veya uslu ifade dene (orn: 80, 10^19)")
        print("2 - Aralikteki sayilari dene")
        print("3 - Virgul ile ayrilmis sayilari dene")
        print("0 - Cikis")
        secim = input("Secimin: ").strip()

        if secim == "0":
            break
        elif secim == "1":
            try:
                girdi = input("Girdi: ")
                log10_x, etiket = girdi_coz(girdi)
                kayitlar = []
                tek_test_log10(log10_x, etiket, kayitlar=kayitlar)
                ozet_yazdir(kayitlar)
            except ValueError as err:
                print(f"Uyari: {err}")
        elif secim == "2":
            try:
                bas = float(input("Baslangic: ").replace(",", "."))
                bit = float(input("Bitis: ").replace(",", "."))
                art = float(
                    input("Artis (varsayilan 1): ").replace(",", ".") or "1"
                )
                kayitlar = []
                x = bas
                while x <= bit + 1e-12:
                    deger = round(x, 10)
                    if deger > 0:
                        tek_test_log10(
                            math.log10(deger),
                            f"{deger:g}",
                            adimlar=(0.1,),
                            kayitlar=kayitlar,
                        )
                    x += art
                ozet_yazdir(kayitlar)
            except Exception:
                print("Gecerli sayilar gir.")
        elif secim == "3":
            raw = input("Sayilari virgul ile gir: ").replace(";", ",")
            parcalar = [p.strip() for p in raw.split(",") if p.strip()]
            kayitlar = []
            for p in parcalar:
                try:
                    log10_x, etiket = girdi_coz(p)
                    tek_test_log10(log10_x, etiket, kayitlar=kayitlar)
                except ValueError as err:
                    print(f"'{p}' atlandi -> {err}")
            if kayitlar:
                ozet_yazdir(kayitlar)


if __name__ == "__main__":
    print(f"Mulprims hazir. Hedef us sayisi: {len(HEDEF_USLER)}")
    kayitlar = []
    tek_test_log10(math.log10(80), "80", kayitlar=kayitlar)
    ozet_yazdir(kayitlar)
    menu()
