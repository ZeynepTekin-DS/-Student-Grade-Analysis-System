import streamlit as st
import joblib
import pandas as pd
import numpy as np

# 1. Modeli Yükle
model = joblib.load('ogrenci_not_tahmin_modeli.pkl')

# 2. Arayüz Tasarımı
st.title("🎓 Öğrenci Final Notu Tahmin Sistemi")
st.write("Öğrencinin bilgilerini girerek final notunu (G3) tahmin edin.")

# Kullanıcıdan Bilgi Alalım
prev_avg = st.slider("Dönem Ortalaması (G1 & G2)", 0.0, 20.0, 10.0)
studytime = st.selectbox("Haftalık Çalışma Süresi", [1, 2, 3, 4], 
                         format_func=lambda x: ["2 saat", "2-5 saat", "5-10 saat", "10 saat"][x-1])
absences = st.number_input("Devamsızlık Sayısı", 0, 93, 0)
freetime = st.slider("Okul Sonrası Boş Vakit (1: Çok Az, 5: Çok Fazla)", 1, 5, 3)
higher = st.radio("Üniversite Hedefi Var mı?", ["yes", "no"])

# 3. Tahmin Butonu
if st.button("Notu Tahmin Et"):
    # Girdileri modelin anlayacağı formata çevirelim
    input_df = pd.DataFrame({
        'prev_avg': [prev_avg],
        'studytime': [studytime],
        'absences': [absences],
        'freetime': [freetime],
        'higher_yes': [1 if higher == 'yes' else 0]
    })
    
    prediction = model.predict(input_df)
    
    # Sonucu Göster
    st.success(f"📌 Tahmin Edilen Final Notu: {prediction[0]:.2f} / 20")
    
    if prediction[0] >= 10:
        st.balloons()
        st.write("🎉 Tebrikler! Öğrenci dersi geçiyor.")
    else:
        st.warning("⚠️ Öğrencinin biraz daha çalışması gerekebilir.")