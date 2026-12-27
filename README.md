# Sinyal Filtreleme

Sistemler ve Sinyal İşleme dersi dönem projesi. Program, seçilen giriş sinyalini alçak geçiren,
yüksek geçiren, band geçiren veya band durduran filtreden geçirip giriş ve çıkışı çizer.

![Programın arayüzü](gorseller/arayuz.png)

## Kurulum ve çalıştırma

Python 3 gerekir. Windows'ta:

    git clone https://github.com/beyzayazicii/sinyal-filtreleme
    cd sinyal-filtreleme
    py -m pip install -r requirements.txt
    py arayuz.py

## Kullanım

1. Giriş sinyalini seçin: sinüs toplamı, kare dalga, testere dişi, gürültülü sinüs veya kendi formülünüz.
2. Filtre türünü, kesim frekansını ve filtre derecesini girin.
3. **Çizdir** butonuna basın.

Giriş sinyali, çıkış sinyali, frekans spektrumu ve filtrenin frekans cevabı çizilir.

![Ayar menüleri](gorseller/ayarlar.png)

### Formül yazma

Zaman değişkeni `t`'dir. `sin`, `cos`, `exp`, `abs`, `sqrt`, `kare`, `testere` ve `pi` kullanılabilir. Örnek:

    2*sin(2*pi*5*t) + cos(2*pi*80*t)

### Sınırlar

- Örnekleme frekansı 1000 Hz olduğu için kesim frekansı 0 ile 500 Hz arasında olmalıdır.
- Filtre derecesi 1 ile 10 arasında bir tam sayıdır.

## Örnek sonuç

Giriş 5, 50 ve 200 Hz'lik üç sinüsün toplamıdır. Her birinin genliği 1, filtre derecesi 4'tür.
Tabloda çıkışta kalan genlikler verilmiştir.

| Filtre | Kesim (Hz) | 5 Hz | 50 Hz | 200 Hz |
|---|---|---|---|---|
| Alçak geçiren | 20 | 0,99 | 0,03 | 0,00 |
| Yüksek geçiren | 100 | 0,00 | 0,06 | 1,00 |
| Band geçiren | 30-70 | 0,01 | 0,98 | 0,00 |
| Band durduran | 30-70 | 1,00 | 0,00 | 1,00 |

## Dosyalar

| Dosya | Görevi |
|---|---|
| `sinyaller.py` | Giriş sinyallerini üretir |
| `filtreler.py` | Butterworth filtresini tasarlar ve uygular, spektrumu hesaplar |
| `arayuz.py` | Arayüz ve grafikler |
