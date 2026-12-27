import numpy as np
from scipy import signal

FS = 1000      # örnekleme frekansı (Hz)
SURE = 1       # sinyal süresi (saniye)


def zaman():
    return np.arange(0, SURE, 1 / FS)


def sinus_toplami(frekanslar, t):
    # her frekans için genliği 1 olan bir sinüs üretip topluyoruz
    x = np.zeros(len(t))
    for f in frekanslar:
        x = x + np.sin(2 * np.pi * f * t)
    return x


def kare_dalga(frekanslar, t):
    return signal.square(2 * np.pi * frekanslar[0] * t)


def testere_disi(frekanslar, t):
    return signal.sawtooth(2 * np.pi * frekanslar[0] * t)


def gurultulu_sinus(frekanslar, t):
    # seed sabit, böylece her çizimde aynı gürültü oluşuyor
    rastgele = np.random.default_rng(1)
    return np.sin(2 * np.pi * frekanslar[0] * t) + rastgele.normal(0, 0.5, len(t))


def formulden_uret(formul, t):
    # formülde kullanılabilecek isimler
    isimler = {"t": t, "pi": np.pi, "sin": np.sin, "cos": np.cos,
               "exp": np.exp, "abs": np.abs, "sqrt": np.sqrt,
               "kare": signal.square, "testere": signal.sawtooth}
    try:
        with np.errstate(all="ignore"):
            x = eval(formul, {"__builtins__": {}}, isimler)
            x = x * np.ones(len(t))      # formül sabit bir sayıysa diziye çevrilir
        if np.iscomplexobj(x):
            raise ValueError("Karmaşık sayılı sinyal desteklenmiyor.")
        gecerli = np.all(np.isfinite(x))
    except Exception:
        raise ValueError("Formül anlaşılamadı. Örnek: 2*sin(2*pi*5*t) + cos(2*pi*80*t)")
    if not gecerli:
        raise ValueError("Formül bazı zamanlarda tanımsız veya sonsuz değer veriyor.")
    return x


SINYALLER = {
    "Sinüs toplamı": sinus_toplami,
    "Kare dalga": kare_dalga,
    "Testere dişi": testere_disi,
    "Gürültülü sinüs": gurultulu_sinus,
}
