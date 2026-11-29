# 🌍 GeçerNot v1.1.2 – Yabancı Diller

GeçerNot, yabancı dil derslerinde ikinci sınavlarda alınması gereken minimum notu hesaplamaya yardımcı olan bir Streamlit uygulamasıdır.

## 📚 Desteklenen Dersler

İngilizce, Almanca, Fransızca, Arapça, Rusça, İspanyolca, İtalyanca, Çince, Japonca, Korece ve Farsça.

## ⚖️ Not Ağırlıkları

| Sınav türü | Ağırlık |
| ---------- | ------- |
| Yazılı     | %50     |
| Dinleme    | %25     |
| Konuşma    | %25     |

Başarı hedefi: **50 puan**

Ağırlıklar, MEB [Yazılı ve Uygulamalı Sınavlar Yönergesi](https://www.meb.gov.tr/yazili-ve-uygulamali-sinavlar-yonergesi-yayimlandi/haber/31189/tr)'ndeki yabancı dil dersi oranlarına dayanır. Tüm diller için aynı ağırlıklar kullanılır.

## 🧮 Nasıl Hesaplanır?

Hesaplama, bir dönemde **iki sınav** yapıldığını ve her bölümün (yazılı, dinleme, konuşma) iki sınavın ortalaması olduğunu varsayar. Birinci sınav notlarınız girildikten sonra, ikinci sınavların üçünden de alınması gereken en düşük ortak not bulunur.

**Örnek:** Birinci yazılı 40, dinleme 60, konuşma 70 ise ikinci sınavların her birinden en az **48** almanız gerekir. 48 ile toplam 50,25 puan olur, 47 ile 49,75 olur.

> Dersiniz için ikiden fazla sınav yapılıyorsa (örneğin haftalık ders saati 6 ve üzeri olan derslerde zümre kararıyla üçüncü bir sınav) bu hesaplama geçerli olmaz.

## 🚀 Nasıl Kullanılır?

1. `languages.py` dosyasındaki kodu kopyalayın.
2. [Streamlit Playground](https://streamlit.io/playground) sayfasını açın.
3. Kodu yapıştırıp çalıştırın.
4. Dersinizi seçin.
5. Birinci yazılı, dinleme ve konuşma notlarınızı girin.
6. "Hedefimi Hesapla" butonuna basın.
7. İkinci sınavlarda almanız gereken minimum ortak notu öğrenin.

## 📁 Dosyalar

- `dil.py` – Uygulama kodu
- `requirements.txt` – Gerekli kütüphaneler (`streamlit`)

## 🛠️ Kullanılan Teknolojiler

- Python
- Streamlit

## 👨‍💻 Geliştirici

GitHub: [@sverige1967](https://github.com/sverige1967)

## ⚠️ Uyarı

GeçerNot, bilgilendirme ve tahmini hesaplama amacıyla geliştirilmiştir. Resmî not hesaplama sistemi değildir. Kesin bilgi için okulunuza ve güncel yönetmeliğe başvurun.
