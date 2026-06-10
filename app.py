import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Konfigurasi Halaman Dashboard
st.set_page_config(
    page_title="Dashboard Kualitas Udara India", page_icon="🍃", layout="wide"
)


# 2. Fungsi untuk Memuat Data (Caching agar Performa Cepat)
@st.cache_data
def load_data():
    # Menggunakan enkoding ISO-8859-1 sesuai karakteristik dataset Anda
    df = pd.read_csv("./data/data.csv", encoding="ISO-8859-1")

    # Validasi dan konversi kolom tanggal
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date", "state"])

    # Ekstraksi Tahun untuk filter
    df["year"] = df["date"].dt.year.astype(int)

    # Imputasi nilai kosong standar dengan median agar grafik tidak putus
    for col in ["so2", "no2", "rspm"]:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())

    return df


# Memuat data ke dalam aplikasi
try:
    df_raw = load_data()
except FileNotFoundError:
    st.error(
        "❌ File 'data(1).csv' tidak ditemukan. Pastikan file berada di folder yang sama dengan skrip ini."
    )
    st.stop()

# --- SIDEBAR: KUMPULAN FILTER ---
st.sidebar.header("⚙️ Pengaturan Filter")

# Mendapatkan tahun minimal dan maksimal dari dataset asli
min_year = int(df_raw["year"].min())
max_year = int(df_raw["year"].max())

# MENAMBAHKAN FILTER TAHUN (Slider Rentang Tahun)
selected_years = st.sidebar.slider(
    "Pilih Rentang Tahun Pemantauan:",
    min_value=min_year,
    max_value=max_year,
    value=(2010, max_year),  # Nilai default awal (dari 2010 hingga tahun terakhir)
)

# Filter tambahan untuk Negara Bagian (State)
all_states = sorted(df_raw["state"].unique())
selected_states = st.sidebar.multiselect(
    "Pilih Negara Bagian (Kosongkan untuk Semua):", options=all_states
)

# --- PROSES FILTER DATA ---
# 1. Terapkan filter rentang tahun yang dipilih dari slider
df_filtered = df_raw[
    (df_raw["year"] >= selected_years[0]) & (df_raw["year"] <= selected_years[1])
]

# 2. Terapkan filter negara bagian jika ada yang dipilih
if selected_states:
    df_filtered = df_filtered[df_filtered["state"].isin(selected_states)]


# --- MAIN PAGE: TAMPILAN DASHBOARD ---
st.title("🍃 Dashboard Analisis Kualitas Udara India")
st.markdown(
    f"Menampilkan data dari rentang tahun **{selected_years[0]}** hingga **{selected_years[1]}**"
)

# Tampilan Key Performance Indicators (KPI) Ringkasan
col_kpi1, col_kpi2, col_kpi3, col_kpi4 = st.columns(4)
with col_kpi1:
    st.metric("Total Data Pantau", f"{len(df_filtered):,}")
with col_kpi2:
    st.metric("Rata-rata RSPM (PM10)", f"{df_filtered['rspm'].mean():.1f} µg/m³")
with col_kpi3:
    st.metric("Rata-rata NO2", f"{df_filtered['no2'].mean():.1f} µg/m³")
with col_kpi4:
    st.metric("Rata-rata SO2", f"{df_filtered['so2'].mean():.1f} µg/m³")

st.markdown("---")

# Tata Letak Grafik Baris Atas
col_graph1, col_graph2 = st.columns(2)

with col_graph1:
    st.subheader("📈 Tren Polutan Utama dari Tahun ke Tahun")
    # Agregasi data rata-rata per tahun berdasarkan data terfilter
    df_trend = df_filtered.groupby("year")[["rspm", "no2", "so2"]].mean().reset_index()
    fig_trend = px.line(
        df_trend,
        x="year",
        y=["rspm", "no2", "so2"],
        labels={"value": "Konsentrasi (µg/m³)", "year": "Tahun", "variable": "Polutan"},
        markers=True,
        color_discrete_sequence=[
            px.colors.qualitative.Set1[0],
            px.colors.qualitative.Set1[1],
            px.colors.qualitative.Set1[2],
        ],
    )
    fig_trend.update_layout(
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_trend, use_container_width=True)

with col_graph2:
    st.subheader("🏭 Tingkat Polusi Berdasarkan Tipe Kawasan")
    df_type = (
        df_filtered.groupby("type")["rspm"]
        .mean()
        .reset_index()
        .sort_values(by="rspm", ascending=False)
    )
    fig_type = px.bar(
        df_type,
        x="rspm",
        y="type",
        orientation="h",
        labels={"rspm": "Rata-rata RSPM (µg/m³)", "type": "Tipe Wilayah"},
        color="rspm",
        color_continuous_scale="Reds",
    )
    st.plotly_chart(fig_type, use_container_width=True)

# Tata Letak Grafik Baris Bawah
st.subheader("🗺️ 10 Negara Bagian dengan Polusi RSPM Tertinggi")
df_state = (
    df_filtered.groupby("state")["rspm"]
    .mean()
    .reset_index()
    .sort_values(by="rspm", ascending=False)
    .head(10)
)
fig_state = px.bar(
    df_state,
    x="state",
    y="rspm",
    labels={"rspm": "Rata-rata RSPM (µg/m³)", "state": "Negara Bagian"},
    color="rspm",
    color_continuous_scale="Viridis",
)
st.plotly_chart(fig_state, use_container_width=True)

# Tampilkan Sampel Data Mentah Terfilter di Bagian Bawah
with st.expander("👀 Lihat Sampel Data Terfilter (100 Baris Pertama)"):
    st.dataframe(df_filtered.head(100))
