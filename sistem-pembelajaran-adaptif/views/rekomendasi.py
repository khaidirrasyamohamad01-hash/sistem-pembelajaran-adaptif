import streamlit as st
import pandas as pd

def tampilkan(model):
    st.title("💡 Rekomendasi Pembelajaran")

    data_masukan = pd.DataFrame(
        [[
            st.session_state.nilai_pretest,
            st.session_state.persen_materi,
            st.session_state.percobaan_kuis,
            st.session_state.nilai_kuis,
        ]],
        columns=["nilai_pretest", "persen_materi", "percobaan_kuis", "nilai_kuis"],
    )
    prediksi = model.predict(data_masukan)[0]

    if prediksi == "Rendah":
        st.error("Kemampuan: Rendah")
        st.write("Rekomendasi: Mengulang materi dasar dan mengerjakan latihan dasar.")
    elif prediksi == "Sedang":
        st.warning("Kemampuan: Sedang")
        st.write("Rekomendasi: Mengerjakan latihan tambahan dan mempelajari kembali materi yang belum dikuasai.")
    else:
        st.success("Kemampuan: Tinggi")
        st.write("Rekomendasi: Mempelajari materi lanjutan dan mengerjakan soal tantangan.")