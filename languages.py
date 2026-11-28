
import streamlit as st
import math

st.set_page_config(
    page_title="GeçerNot v1.1.2",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 GeçerNot v1.1.2")
st.subheader("Yabancı Diller")

diller = [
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
    "Farsça"
]

dil = st.selectbox(
    "Dersinizi seçin",
    diller
)

st.info(
    "Yazılı %50 | Dinleme %25 | Konuşma %25"
)

st.caption("Başarı hedefi: 50 puan")

st.divider()

st.subheader("Birinci sınav notları")

y1 = st.number_input(
    "Birinci yazılı notu",
    min_value=0,
    max_value=100,
    value=50
)

d1 = st.number_input(
    "Birinci dinleme notu",
    min_value=0,
    max_value=100,
    value=50
)

k1 = st.number_input(
    "Birinci konuşma notu",
    min_value=0,
    max_value=100,
    value=50
)

if st.button("Hedefimi Hesapla", use_container_width=True):

    gereken = math.ceil(
        (50 - 0.25*y1 - 0.125*d1 - 0.125*k1) / 0.5
    )

    st.divider()
    st.subheader(f"{dil} – İkinci sınav hedefiniz")

    if gereken <= 0:
        st.success(
            "İkinci üç sınavdan 0 alsanız bile "
            "50 puan hedefini karşılıyorsunuz."
        )

    elif gereken <= 100:
        st.write(f"**İkinci yazılı:** En az {gereken}")
        st.write(f"**İkinci dinleme:** En az {gereken}")
        st.write(f"**İkinci konuşma:** En az {gereken}")

        st.success(
            f"Üç sınavdan da {gereken} alırsanız "
            "50 puan hedefine ulaşırsınız."
        )

    else:
        st.error(
            "İkinci üç sınavdan 100 alsanız bile "
            "50 puan hedefine ulaşamıyorsunuz."
        )

st.divider()

st.caption("GeçerNot v1.1.2 | Yabancı Diller")
st.caption("GitHub: @sverige1967")
st.caption("Basitleştirilmiş hesaplama aracıdır.")
