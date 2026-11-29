import math

import streamlit as st

# --- Ayarlar: hedef ve ağırlıklar tek yerden değişir -------------------
HEDEF_PUAN = 50
AGIRLIKLAR = {"yazili": 0.50, "dinleme": 0.25, "konusma": 0.25}

DILLER = [
    "İngilizce",
    "Almanca",
    "Fransızca",
    "Arapça",
    "Rusça",
    "İspanyolca",
    "İtalyanca",
    "Çince",
    "Japonca",
    "Korece",
    "Farsça",
]


def hesapla(y1, d1, k1, hedef=HEDEF_PUAN, agirliklar=AGIRLIKLAR):
    """İkinci sınavlarda üç bileşenden de alınması gereken en düşük ortak notu verir.

    Her bileşenin (yazılı, dinleme, konuşma) iki sınavın ortalaması olduğu varsayılır.
    """
    ilk = {"yazili": y1, "dinleme": d1, "konusma": k1}
    ilk_katki = sum(agirliklar[ad] / 2 * ilk[ad] for ad in ilk)
    ikinci_katsayi = sum(agirliklar.values()) / 2
    return math.ceil(round((hedef - ilk_katki) / ikinci_katsayi, 9))


def yuzde(ad):
    return round(AGIRLIKLAR[ad] * 100)


st.set_page_config(
    page_title="GeçerNot v1.1.2",
    page_icon="🌍",
    layout="centered",
)

st.title("🌍 GeçerNot v1.1.2")
st.subheader("Yabancı Diller")

dil = st.selectbox("Dersinizi seçin", DILLER)

st.info(
    f"Yazılı %{yuzde('yazili')} | "
    f"Dinleme %{yuzde('dinleme')} | "
    f"Konuşma %{yuzde('konusma')}"
)
st.caption(f"Başarı hedefi: {HEDEF_PUAN} puan")

st.divider()

st.subheader("Birinci sınav notları")

y1 = st.number_input("Birinci yazılı notu", min_value=0, max_value=100, value=50)
d1 = st.number_input("Birinci dinleme notu", min_value=0, max_value=100, value=50)
k1 = st.number_input("Birinci konuşma notu", min_value=0, max_value=100, value=50)

if st.button("Hedefimi Hesapla", use_container_width=True):
    gereken = hesapla(y1, d1, k1)

    st.divider()
    st.subheader(f"{dil} – İkinci sınav hedefiniz")

    if gereken <= 0:
        st.success(
            f"İkinci sınavlardan 0 alsanız bile {HEDEF_PUAN} puan hedefini karşılıyorsunuz."
        )
    elif gereken <= 100:
        st.write(f"**İkinci yazılı:** En az {gereken}")
        st.write(f"**İkinci dinleme:** En az {gereken}")
        st.write(f"**İkinci konuşma:** En az {gereken}")
        st.success(
            f"Üç sınavdan da {gereken} alırsanız {HEDEF_PUAN} puan hedefine ulaşırsınız."
        )
    else:
        st.error(
            f"İkinci sınavlardan 100 alsanız bile {HEDEF_PUAN} puan hedefine ulaşamıyorsunuz."
        )

st.divider()

st.caption("GeçerNot v1.1.2 | Yabancı Diller")
st.caption("GitHub: @sverige1967")
st.caption("Basitleştirilmiş hesaplama aracıdır.")
