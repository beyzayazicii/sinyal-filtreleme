import tkinter as tk
from tkinter import ttk, messagebox

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

from sinyaller import FS, SINYALLER, formulden_uret, zaman
from filtreler import FILTRELER, filtre_tasarla, filtrele, frekans_cevabi, spektrum

FORMUL = "Kendi formülüm"


def sayi_oku(kutu, ad):
    try:
        return float(kutu.get().replace(",", "."))
    except ValueError:
        raise ValueError(f"{ad} için bir sayı girin.")


class Uygulama:
    def __init__(self, pencere):
        self.pencere = pencere
        pencere.title("Sinyal Filtreleme")
        pencere.geometry("1150x700")

        panel = ttk.Frame(pencere, padding=12)
        panel.pack(side="left", fill="y")

        self.sinyal = self.secim_ekle(panel, "Giriş sinyali", list(SINYALLER) + [FORMUL])
        self.sinyal.bind("<<ComboboxSelected>>", self.sinyal_degisti)
        self.frekanslar = self.kutu_ekle(panel, "Sinyal frekansları (Hz)", "5 50 200")
        ttk.Label(panel, text="Toplam için boşlukla ayırın.\nDiğerlerinde ilk değer kullanılır.",
                  foreground="gray").pack(anchor="w")
        self.formul = self.kutu_ekle(panel, "Formül x(t)", "2*sin(2*pi*5*t) + cos(2*pi*80*t)")

        self.filtre = self.secim_ekle(panel, "Filtre türü", list(FILTRELER))
        self.filtre.bind("<<ComboboxSelected>>", self.filtre_degisti)
        self.f1 = self.kutu_ekle(panel, "Kesim / alt kesim (Hz)", "20")
        self.f2 = self.kutu_ekle(panel, "Üst kesim (Hz)", "70")
        self.derece = self.kutu_ekle(panel, "Filtre derecesi (1-10)", "4")

        ttk.Button(panel, text="Çizdir", command=self.cizdir).pack(fill="x", pady=15)

        sag = ttk.Frame(pencere)
        sag.pack(side="right", fill="both", expand=True)
        self.sekil = Figure(layout="constrained")
        self.tuval = FigureCanvasTkAgg(self.sekil, sag)
        NavigationToolbar2Tk(self.tuval, sag)
        self.tuval.get_tk_widget().pack(fill="both", expand=True)

        self.sinyal_degisti()
        self.filtre_degisti()
        self.cizdir()

    def secim_ekle(self, panel, yazi, secenekler):
        ttk.Label(panel, text=yazi).pack(anchor="w", pady=(10, 0))
        kutu = ttk.Combobox(panel, values=secenekler, state="readonly", width=24)
        kutu.current(0)
        kutu.pack(anchor="w")
        return kutu

    def kutu_ekle(self, panel, yazi, deger):
        ttk.Label(panel, text=yazi).pack(anchor="w", pady=(10, 0))
        kutu = ttk.Entry(panel, width=27)
        kutu.insert(0, deger)
        kutu.pack(anchor="w")
        return kutu

    def sinyal_degisti(self, olay=None):
        formul_secili = self.sinyal.get() == FORMUL
        self.formul.config(state="normal" if formul_secili else "disabled")
        self.frekanslar.config(state="disabled" if formul_secili else "normal")

    def filtre_degisti(self, olay=None):
        # üst kesim sadece band filtrelerinde gerekli
        band = self.filtre.get().startswith("Band")
        self.f2.config(state="normal" if band else "disabled")

    def frekanslari_oku(self):
        try:
            liste = [float(f.replace(",", ".")) for f in self.frekanslar.get().split()]
        except ValueError:
            raise ValueError("Sinyal frekansları sayı olmalı. Örnek: 5 50 200")
        if not liste:
            raise ValueError("En az bir sinyal frekansı girin.")
        for f in liste:
            if not 0 < f < FS / 2:
                raise ValueError(f"Sinyal frekansı 0 ile {FS / 2:g} Hz arasında olmalı.")
        return liste

    def giris_sinyali(self, t):
        if self.sinyal.get() == FORMUL:
            return formulden_uret(self.formul.get(), t)
        return SINYALLER[self.sinyal.get()](self.frekanslari_oku(), t)

    def cizdir(self):
        t = zaman()
        try:
            x = self.giris_sinyali(t)
            f1 = sayi_oku(self.f1, "Kesim frekansı")
            f2 = None
            if self.filtre.get().startswith("Band"):
                f2 = sayi_oku(self.f2, "Üst kesim frekansı")
            derece = sayi_oku(self.derece, "Filtre derecesi")
            sos = filtre_tasarla(self.filtre.get(), derece, f1, f2, FS)
        except ValueError as hata:
            messagebox.showerror("Hatalı giriş", str(hata))
            return

        y = filtrele(sos, x)

        self.sekil.clear()
        g = self.sekil.subplots(2, 2)

        g[0, 0].plot(t, x)
        g[0, 0].set(title="Giriş sinyali", xlabel="Zaman (s)", ylabel="Genlik")

        g[0, 1].plot(t, y, color="tab:red")
        g[0, 1].set(title=f"Çıkış sinyali ({self.filtre.get()})",
                    xlabel="Zaman (s)", ylabel="Genlik")

        f, X = spektrum(x, FS)
        f, Y = spektrum(y, FS)
        g[1, 0].plot(f, X, label="Giriş")
        g[1, 0].plot(f, Y, color="tab:red", linestyle="--", label="Çıkış")
        g[1, 0].set(title="Frekans spektrumu", xlabel="Frekans (Hz)", ylabel="Genlik")
        g[1, 0].legend()

        f, H = frekans_cevabi(sos, FS)
        g[1, 1].plot(f, H, color="tab:green")
        g[1, 1].set(title="Filtrenin frekans cevabı", xlabel="Frekans (Hz)", ylabel="Kazanç")

        for eksen in g.flat:
            eksen.grid(alpha=0.4)
        self.tuval.draw()


if __name__ == "__main__":
    pencere = tk.Tk()
    Uygulama(pencere)
    pencere.mainloop()
