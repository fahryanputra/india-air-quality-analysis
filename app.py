import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 1. KONFIGURASI HALAMAN (Front-End & Theme Layout)
st.set_page_config(
    page_title="Dashboard Kualitas Udara Nasional",
    page_icon="🍃",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject Custom CSS untuk mempercantik UI & Font (Tailwind-like styling)
st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }
    .metric-card {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 12px;
        border-left: 6px solid #ef4444;
        box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);
        margin-bottom: 20px;
    }
    .metric-title {
        color: #94a3b8;
        font-size: 14px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .metric-value {
        color: #f8fafc;
        font-size: 32px;
        font-weight: 700;
        margin-top: 5px;
    }
    .metric-desc {
        color: #cbd5e1;
        font-size: 13px;
        margin-top: 8px;
        font-style: italic;
    }
</style>
""",
    unsafe_allow_html=True,
)


# 2. MOCK DATA (Simulasi dataset Anda yang sudah divalidasi & dibersihkan)
# Catatan: Dalam produksi, ganti bagian ini dengan -> pd.read_csv("data(1).csv")
@st.cache_data
# 2. SELEKSI & VALIDASI DATA ASLI (Menggunakan data(1).csv Anda)
# 2. SELEKSI & VALIDASI DATA ASLI (Menggunakan data(1).csv Anda)
@st.cache_data
def load_data():
    # Pastikan file "data(1).csv" berada di folder yang sama dengan file app.py Anda
    df = pd.read_csv("./data/data.csv", encoding="ISO-8859-1")

    # Validasi 1: Konversi kolom 'date' menjadi tipe Datetime agar filter waktu berfungsi
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Hapus baris jika kolom 'date' atau 'state' kosong agar dashboard tidak error
    df = df.dropna(subset=["date", "state"])

    # Validasi 2: Buat kolom pembantu untuk pengelompokan Tren Waktu (Tahun dan Bulan)
    df["year"] = df["date"].dt.year
    df["month_year"] = df["date"].dt.to_period("M").astype(str)

    # Validasi 3: Mengisi nilai kosong (Imputasi Ringan) demi visualisasi publik yang rapi
    # Jika pm2_5 kosong, kita isi dengan nilai 0 atau bisa menggunakan pendekatan rasio
    df["pm2_5"] = df["pm2_5"].fillna(0)
    df["rspm"] = df["rspm"].fillna(0)
    df["so2"] = df["so2"].fillna(0)
    df["no2"] = df["no2"].fillna(0)

    # Validasi 4: Bersihkan teks pada kolom 'type' agar seragam di filter sidebar
    df["type"] = df["type"].fillna("Unknown")
    df["type"] = df["type"].replace(
        {
            "Residential, Rural and other Areas": "Residential Areas",
            "RIRUO": "Industrial/Residential Mix",
        }
    )

    return df


df = load_data()

# 3. SIDEBAR / FILTER CONTROL (Interaktivitas BI)
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/826/826923.png", width=80)
st.sidebar.title("Navigasi & Filter")
st.sidebar.markdown("Sesuaikan wilayah pantauan Anda di bawah ini:")

# Filter State
available_states = df["state"].unique()
selected_state = st.sidebar.selectbox("Pilih Negara Bagian / State", available_states)

# Filter Dataset Berdasarkan Pilihan
filtered_df = df[df["state"] == selected_state]

# Filter Tipe Lokasi
available_types = filtered_df["type"].unique()
selected_type = st.sidebar.multiselect(
    "Tipe Kawasan", available_types, default=available_types
)
final_df = filtered_df[filtered_df["type"].isin(selected_type)]

# 4. HEADER UTAMA DASHBOARD
st.markdown(
    "<h1 style='text-align: left; color: #333333; margin-bottom: 0px;'>🍃 EcoAir BI: Pantau Polusi Udara</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='color: #64748b; font-size: 16px; margin-bottom: 30px;'>Dashboard Informasi Kualitas Udara Real-Time untuk Masyarakat Umum</p>",
    unsafe_allow_html=True,
)

# 5. BARIS UTAMA: KPI UTAMA (Menggunakan HTML Card Berwarna Kontras)
latest_data = (
    final_df.sort_values(by="date", ascending=False).iloc[0]
    if not final_df.empty
    else None
)

if latest_data is not None:
    # Menentukan kategori warna berdasarkan ambang batas RSPM/PM2.5 (Standar Edukasi Publik)
    rspm_val = latest_data["rspm"]
    if rspm_val > 100:
        status_color = "#ef4444"  # Merah
        status_txt = f"{int(rspm_val)} - TIDAK SEHAT"
        status_desc = "🚨 Udara kurang sehat untuk kelompok sensitif. Gunakan masker saat beraktivitas di luar rumah."
    elif rspm_val > 50:
        status_color = "#f59e0b"  # Kuning
        status_txt = f"{int(rspm_val)} - SEDANG"
        status_desc = "⚠️ Kualitas udara dapat diterima, tetapi beberapa polutan mungkin berdampak bagi sebagian orang."
    else:
        status_color = "#10b981"  # Hijau
        status_txt = f"{int(rspm_val)} - BAIK"
        status_desc = "✅ Kualitas udara sangat baik dan aman untuk melakukan aktivitas luar ruangan!"

    # Tampilkan KPI Menggunakan Layout Kolom Streamlit
    col_kpi1, col_kpi2 = st.columns([2, 1])

    with col_kpi1:
        st.markdown(
            f"""
        <div class="metric-card" style="border-left-color: {status_color};">
            <div class="metric-title">STATUS KUALITAS UDARA HARI INI ({latest_data["location"]})</div>
            <div class="metric-value" style="color: {status_color};">{status_txt}</div>
            <div class="metric-desc">{status_desc}</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    with col_kpi2:
        # Polutan dominan penentu indeks
        st.markdown(
            f"""
        <div class="metric-card" style="border-left-color: #6366f1;">
            <div class="metric-title">POLUTAN UTAMA DOMINAN</div>
            <div class="metric-value">RSPM (PM10)</div>
            <div class="metric-desc">Partikel mikro debu industri & kendaraan menjadi pemicu polusi tertinggi di area ini.</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

st.markdown("---")

# 6. BARIS KEDUA: GRAFIK TREN WAKTU & KOMPARASI DETAIL POLUTAN
col_graph1, col_graph2 = st.columns([2, 1])

with col_graph1:
    st.subheader("📈 Tren Kualitas Udara Bulanan")
    # Agregasi data bulanan untuk melihat trend
    monthly_df = (
        final_df.groupby("month_year")[["rspm", "pm2_5", "no2", "so2"]]
        .mean()
        .reset_index()
    )

    # Line Chart Plotly (Gaya Modern Dark)
    fig_trend = px.line(
        monthly_df,
        x="month_year",
        y="rspm",
        labels={"month_year": "Bulan", "rspm": "Konsentrasi RSPM (µg/m³)"},
        template="plotly_dark",
    )
    fig_trend.update_traces(line_color="#06b6d4", line_width=4)
    # Tambahkan garis batas aman WHO / Nasional
    fig_trend.add_hline(
        y=60,
        line_dash="dash",
        line_color="#ef4444",
        annotation_text="Batas Aman Tahunan (60 µg/m³)",
    )
    fig_trend.update_layout(
        margin=dict(l=20, r=20, t=20, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig_trend, use_container_width=True)

with col_graph2:
    st.subheader("🧪 Detail Kandungan Polutan")
    if latest_data is not None:
        # Membuat Radar/Bar Chart mini untuk kandungan kimia udara
        pollutants = ["SO2", "NO2", "PM2.5", "RSPM"]
        values = [
            latest_data["so2"],
            latest_data["no2"],
            latest_data["pm2_5"],
            latest_data["rspm"],
        ]

        fig_bar = go.Figure(
            go.Bar(
                x=values,
                y=pollutants,
                orientation="h",
                marker_color=["#10b981", "#3b82f6", "#f59e0b", "#ef4444"],
            )
        )
        fig_bar.update_layout(
            template="plotly_dark",
            margin=dict(l=20, r=20, t=20, b=20),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_title="Konsentrasi (µg/m³)",
        )
        st.plotly_chart(fig_bar, use_container_width=True)

st.markdown("---")

# 7. BARIS KETIGA: KOMPARASI ANTAR WILAYAH (LEADERBOARD)
st.subheader("📍 Peringkat Polusi Berdasarkan Lokasi")
st.markdown(
    "Membantu masyarakat melihat wilayah mana saja di Negara Bagian terpilih yang memiliki tingkat polusi tertinggi."
)

# Ambil rata-rata polusi per lokasi
leaderboard_df = (
    final_df.groupby("location")["rspm"]
    .mean()
    .reset_index()
    .sort_values(by="rspm", ascending=False)
)

fig_leaderboard = px.bar(
    leaderboard_df,
    x="rspm",
    y="location",
    orientation="h",
    color="rspm",
    color_continuous_scale=px.colors.sequential.Reds,
    labels={"rspm": "Rata-rata RSPM", "location": "Nama Lokasi/Kota"},
    template="plotly_dark",
)
fig_leaderboard.update_layout(
    margin=dict(l=20, r=20, t=10, b=10),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
)
st.plotly_chart(fig_leaderboard, use_container_width=True)

# 8. FOOTER DATA VALIDATION INFO
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    """
<div style="text-align: center; color: #64748b; font-size: 12px; border-top: 1px solid #334155; padding-top: 20px;">
    Sumber Data Eksplorasi: Air Quality Dataset (Dibersihkan untuk Publik) | Pembaruan Sistem Otomatis Berbasis Dimensi Tanggal.
</div>
""",
    unsafe_allow_html=True,
)
