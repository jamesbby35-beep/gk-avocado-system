import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

# Mengatur judul halaman web
st.set_page_config(page_title="GK Avocado Village", layout="wide")
st.title("🥑 Sistem Informasi GK Avocado Village")
st.write("Pusat Data Kontrol untuk Pekerja Lapangan dan Pemegang Saham")

file_db = 'database_gkvillage.csv'

# Pastikan database sudah siap
if not os.path.exists(file_db):
    df_baru = pd.DataFrame(columns=['Tanggal', 'Aktivitas', 'Lokasi_Blok', 'Jumlah_Pohon'])
    df_baru.to_csv(file_db, index=False)

# Membagi halaman web menjadi 2 kolom (Kiri untuk Pekerja, Kanan untuk Investor)
kolom_pekerja, kolom_investor = st.columns([1, 2])

# =========================================================
# KOLOM KIRI: FORM INPUT UNTUK PEKERJA
# =========================================================
with kolom_pekerja:
    st.header("🌾 Input Aktivitas Pekerja")
    
    with st.form(key='form_pekerja', clear_on_submit=True):
        aktivitas = st.selectbox(
            'Pilih Jenis Aktivitas:',
            ['Penyiraman', 'Pemupukan', 'Penyemprotan Hama', 'Pemanenan']
        )
        blok = st.text_input('Lokasi / Blok Kebun:', placeholder='Contoh: Blok A-05')
        jumlah = st.slider('Jumlah Pohon yang Ditangani:', 1, 100, 10)
        
        tombol_submit = st.form_submit_button(label='Kirim Laporan')
        
        if tombol_submit:
            tanggal_sekarang = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            data_baru = pd.DataFrame({
                'Tanggal': [tanggal_sekarang],
                'Aktivitas': [aktivitas],
                'Lokasi_Blok': [blok if blok else "Tanpa Blok"],
                'Jumlah_Pohon': [jumlah]
            })
            data_baru.to_csv(file_db, mode='a', header=False, index=False)
            st.success(f"✅ Sukses mencatat {aktivitas} di {blok} sebanyak {jumlah} pohon!")

# =========================================================
# KOLOM KANAN: DASHBOARD UNTUK PEMEGANG SAHAM
# =========================================================
with kolom_investor:
    st.header("📊 Dashboard Pemegang Saham")
    
    # Membaca data terbaru
    df_kebun = pd.read_csv(file_db)
    
    if not df_kebun.empty:
        # Grafik 1: Total Volume Aktivitas
        df_ringkasan = df_kebun.groupby('Aktivitas')['Jumlah_Pohon'].sum().reset_index()
        fig_aktivitas = px.bar(
            df_ringkasan, x='Aktivitas', y='Jumlah_Pohon', text='Jumlah_Pohon',
            title='Total Volume Perawatan Tanaman', color='Aktivitas'
        )
        st.plotly_chart(fig_aktivitas, use_container_width=True)
        
        # Grafik 2: Tabel Riwayat Terakhir
        st.subheader("📋 Log Aktivitas Terbaru Terbanyak")
        st.dataframe(df_kebun.tail(5), use_container_width=True)
    else:
        st.info("Belum ada data aktivitas yang tercatat. Silakan isi form di sebelah kiri.")