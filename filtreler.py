import numpy as np
from scipy import signal

# arayüzdeki isim -> scipy'deki karşılığı
FILTRELER = {
    "Alçak geçiren": "lowpass",
    "Yüksek geçiren": "highpass",
    "Band geçiren": "bandpass",
    "Band durduran": "bandstop",
}


def filtre_tasarla(tur, derece, f1, f2, fs):
    """Alçak ve yüksek geçirende sadece f1, band filtrelerinde f1 ve f2 kullanılır."""
    if derece not in range(1, 11):
        raise ValueError("Filtre derecesi 1 ile 10 arasında bir tam sayı olmalı.")

    if tur in ("Band geçiren", "Band durduran"):
        if f1 >= f2:
            raise ValueError("Alt kesim frekansı üst kesimden küçük olmalı.")
        kesim = [f1, f2]
        en_buyuk = f2
    else:
        kesim = f1
        en_buyuk = f1

    # Nyquist: kesim frekansı fs/2'den küçük olmak zorunda
    if not (f1 > 0 and en_buyuk < fs / 2):
        raise ValueError(f"Kesim frekansı 0 ile {fs / 2:g} Hz arasında olmalı.")

    return signal.butter(int(derece), kesim, btype=FILTRELER[tur], fs=fs, output="sos")


def filtrele(sos, x):
    return signal.sosfilt(sos, x)


def spektrum(x, fs):
    # FFT ile sinyalin içindeki frekansların genliğini buluyoruz
    n = len(x)
    genlik = 2 * np.abs(np.fft.rfft(x)) / n
    genlik[0] = genlik[0] / 2       # 0 Hz (DC) bileşeni ikiyle çarpılmaz
    return np.fft.rfftfreq(n, 1 / fs), genlik


def frekans_cevabi(sos, fs):
    f, h = signal.sosfreqz(sos, worN=2000, fs=fs)
    return f, np.abs(h)
