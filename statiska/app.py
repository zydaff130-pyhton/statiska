import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- Konfigurasi Halaman ---
st.set_page_config(
    page_title="Virtual Lab Statistika Interaktif",
    layout="wide"
)

st.title("🔬 Virtual Lab Statistika Interaktif")
st.markdown("Eksplorasi Mean, Median, Modus, dan Sebaran Data!")

# --- Bagian Input Data ---
st.sidebar.header("⚙️ Pengaturan Data")
input_option = st.sidebar.radio(
    "Pilih Metode Input Data:",
    ("Input Manual", "Hasilkan Data Acak")
)

data = []

if input_option == "Input Manual":
    st.sidebar.markdown("Pisahkan angka dengan koma (misalnya: 10, 15, 20, 20, 25)")
    data_str = st.sidebar.text_area("Masukkan Data:", "10, 15, 20, 20, 25, 30, 35")
    try:
        data = [float(x.strip()) for x in data_str.split(',') if x.strip()]
    except ValueError:
        st.error("Pastikan semua input adalah angka yang dipisahkan oleh koma.")

elif input_option == "Hasilkan Data Acak":
    N = st.sidebar.slider("Jumlah Data (N):", 10, 100, 30)
    min_val = st.sidebar.number_input("Nilai Minimum:", 1, 100, 1)
    max_val = st.sidebar.number_input("Nilai Maksimum:", 1, 100, 50)
    
    if max_val <= min_val:
        st.sidebar.error("Maksimum harus lebih besar dari Minimum.")
    else:
        # Menghasilkan data acak (Integer/Diskret)
        data = np.random.randint(min_val, max_val + 1, N).tolist()

# Pastikan data ada sebelum diproses
if data:
    df = pd.Series(data)
    
    st.header("📋 Data Sampel")
    st.dataframe(df, use_container_width=True)
    st.info(f"Jumlah Titik Data (N): **{len(data)}**")

    st.markdown("---")

    # --- Bagian Perhitungan Statistika ---
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("🎯 Ukuran Pemusatan Data")
        
        # Mean (Rata-rata)
        mean_val = df.mean()
        st.metric("Rata-rata (Mean)", f"{mean_val:.2f}")
        st.markdown("> *Titik keseimbangan data.*")
        
        # Median (Nilai Tengah)
        median_val = df.median()
        st.metric("Nilai Tengah (Median)", f"{median_val:.2f}")
        st.markdown("> *Nilai yang membagi data menjadi dua kelompok yang sama besar.*")
        
        # Mode (Modus)
        # Handle multiple modes
        modes = df.mode()
        mode_str = ', '.join([f"{m:.2f}" for m in modes.tolist()])
        st.metric("Modus (Mode)", mode_str)
        st.markdown("> *Nilai yang paling sering muncul.*")

    with col2:
        st.header("🔄 Ukuran Penyebaran Data")
        
        # Range (Jangkauan)
        range_val = df.max() - df.min()
        st.metric("Jangkauan (Range)", f"{range_val:.2f}")
        st.markdown("> *Perbedaan antara nilai terbesar dan terkecil.*")

        # Standard Deviation (Standar Deviasi)
        std_dev_val = df.std()
        st.metric("Standar Deviasi", f"{std_dev_val:.2f}")
        st.markdown("> *Rata-rata jarak setiap titik data dari rata-rata (Mean). Semakin kecil, semakin rapat datanya.*")

        # Variance (Variansi)
        variance_val = df.var()
        st.metric("Variansi (Variance)", f"{variance_val:.2f}")
        st.markdown("> *Standar Deviasi dikuadratkan.*")

    st.markdown("---")

    # --- Bagian Visualisasi Data ---
    st.header("📊 Visualisasi Distribusi Data")
    
    # Histogram
    st.subheader("Histogram")
    fig_hist, ax_hist = plt.subplots()
    df.plot.hist(ax=ax_hist, bins=10, edgecolor='black', alpha=0.7)
    ax_hist.set_title("Distribusi Frekuensi Data")
    ax_hist.set_xlabel("Nilai Data")
    ax_hist.set_ylabel("Frekuensi")
    st.pyplot(fig_hist)
    st.markdown("> **Interpretasi:** Memperlihatkan seberapa sering nilai-nilai tertentu muncul dalam data (frekuensi).")
    

[Image of a histogram showing a data distribution]


    # Box Plot
    st.subheader("Box Plot (Diagram Kotak Garis)")
    fig_box, ax_box = plt.subplots()
    df.plot.box(ax=ax_box, vert=False)
    ax_box.set_title("Ringkasan 5 Angka (Five Number Summary)")
    ax_box.set_xlabel("Nilai Data")
    st.pyplot(fig_box)
    st.markdown("> **Interpretasi:** Menunjukkan Kuartil (Q1, Q2/Median, Q3), Nilai Minimum, dan Nilai Maksimum, serta mengidentifikasi data *Outlier*.")
    

[Image of a box plot showing median and quartiles]

    
else:
    st.warning("Silakan masukkan atau hasilkan data di panel samping (sidebar) untuk memulai lab.")

# --- Bagian Penjelasan Konsep ---
st.sidebar.markdown("---")
st.sidebar.header("💡 Konsep Cepat")
st.sidebar.markdown(
    """
    * **Mean:** Dipengaruhi oleh *outlier*.
    * **Median:** Tahan terhadap *outlier*.
    * **Standar Deviasi:** Mengukur seberapa jauh data tersebar dari Mean.
    """
)
