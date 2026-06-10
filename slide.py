from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Initialize Presentation
prs = Presentation()
prs.slide_width = Inches(13.333)  # 16:9 Widescreen
prs.slide_height = Inches(7.5)

# Color Palette Definitions
C_DARK_NAVY = RGBColor(30, 41, 59)  # #1e293b
C_CHARCOAL = RGBColor(71, 85, 105)  # #475569
C_WHITE = RGBColor(255, 255, 255)
C_LIGHT_BG = RGBColor(248, 250, 252)  # #f8fafc
C_CRIMSON = RGBColor(239, 68, 68)  # #ef4444
C_EMERALD = RGBColor(16, 185, 129)  # #10b981
C_ACCENT_BLUE = RGBColor(14, 165, 233)  # #0ea5e9


# Helper function to clear margins
def set_margins_zero(tf):
    tf.margin_left = Inches(0)
    tf.margin_right = Inches(0)
    tf.margin_top = Inches(0)
    tf.margin_bottom = Inches(0)


# Helper function to add a standard slide header
def add_slide_header(slide, title_text):
    # Base background color
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = C_LIGHT_BG

    # Title text box
    title_box = slide.shapes.add_textbox(
        Inches(0.8), Inches(0.5), Inches(11.7), Inches(0.8)
    )
    tf = title_box.text_frame
    tf.word_wrap = True
    set_margins_zero(tf)
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = "Arial"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = C_DARK_NAVY

    # Underline decoration
    line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.4), Inches(2.0), Inches(0.05)
    )
    line.fill.solid()
    line.fill.fore_color.rgb = C_ACCENT_BLUE
    line.line.color.rgb = C_ACCENT_BLUE


# --- SLIDE 1: TITLE SLIDE (Dark Theme for Impact) ---
blank_slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(blank_slide_layout)
bg = slide.background
fill = bg.fill
fill.solid()
fill.fore_color.rgb = C_DARK_NAVY

# Main Title
title_box = slide.shapes.add_textbox(
    Inches(1.0), Inches(2.2), Inches(11.333), Inches(2.0)
)
tf = title_box.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Analisis Faktor Dominan Kualitas Udara di India"
p.font.name = "Arial"
p.font.size = Pt(40)
p.font.bold = True
p.font.color.rgb = C_WHITE

p2 = tf.add_paragraph()
p2.text = "Pendekatan Explainable Machine Learning untuk Kebijakan Publik"
p2.font.name = "Arial"
p2.font.size = Pt(22)
p2.font.color.rgb = C_ACCENT_BLUE
p2.space_before = Pt(10)

# Footer Info
footer_box = slide.shapes.add_textbox(
    Inches(1.0), Inches(5.5), Inches(5.0), Inches(1.0)
)
tf_f = footer_box.text_frame
p_f = tf_f.paragraphs[0]
p_f.text = "Presenter: Tim Data Analyst\nTanggal: 10 Juni 2026\nLaporan Akhir Eksekutif"
p_f.font.name = "Arial"
p_f.font.size = Pt(12)
p_f.font.color.rgb = RGBColor(148, 163, 184)

# --- SLIDE 2: EXECUTIVE SUMMARY ---
slide = prs.slides.add_slide(blank_slide_layout)
add_slide_header(slide, "1. Ringkasan Eksekutif")

# Content boxes using a grid layout
col1 = slide.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(5.5), Inches(4.5))
tf1 = col1.text_frame
tf1.word_wrap = True
p = tf1.paragraphs[0]
p.text = "Pesan Utama"
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = C_ACCENT_BLUE
p.space_after = Pt(14)

bullets1 = [
    "Model prediktif mengidentifikasi RSPM (PM10) dan NO2 sebagai kontributor utama krisis kualitas udara nasional.",
    "Akurasi model mencapai 91.4%, memberikan fondasi empiris yang sangat kuat untuk pengambilan keputusan.",
    "Transparansi penuh dicapai menggunakan metode Explainable AI (XAI) untuk membedah bias internal model.",
]
for b in bullets1:
    p_b = tf1.add_paragraph()
    p_b.text = "• " + b
    p_b.font.size = Pt(15)
    p_b.font.color.rgb = C_CHARCOAL
    p_b.space_after = Pt(10)

col2 = slide.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.5), Inches(4.5))
tf2 = col2.text_frame
tf2.word_wrap = True
p = tf2.paragraphs[0]
p.text = "Fokus Intervensi"
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = C_CRIMSON
p.space_after = Pt(14)

bullets2 = [
    "Pengendalian ketat emisi sektor industri stasioner di wilayah episentrum polusi (cth. West Bengal).",
    "Manajemen emisi bergerak (transportasi) melalui pembatasan kendaraan berat di pusat kota.",
    "Intervensi berbasis waktu khusus pada kuartal keempat (musim dingin) akibat faktor retensi polutan atmosfer.",
]
for b in bullets2:
    p_b = tf2.add_paragraph()
    p_b.text = "• " + b
    p_b.font.size = Pt(15)
    p_b.font.color.rgb = C_CHARCOAL
    p_b.space_after = Pt(10)


# --- SLIDE 3: BACKGROUND & URGENCY ---
slide = prs.slides.add_slide(blank_slide_layout)
add_slide_header(slide, "2. Latar Belakang & Urgensi Analisis")

content = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(11.7), Inches(4.5))
tf = content.text_frame
tf.word_wrap = True

points = [
    (
        "Krisis Polusi Udara Ambien",
        "Pertumbuhan urbanisasi, perluasan sektor industri, dan lonjakan volume kendaraan bermotor di India berkontribusi langsung pada degradasi kualitas udara ekstrem, mengancam kesehatan publik secara masif.",
    ),
    (
        "Kelemahan Evaluasi Konvensional",
        "Pendekatan monitoring tradisional hanya menyajikan konsentrasi parameter mentah secara parsial, tanpa memetakan bobot pengaruh relatif atau kausalitas struktural antar-polutan.",
    ),
    (
        "Solusi Explainable AI (XAI)",
        "Mengintegrasikan machine learning untuk klasifikasi prediktif, sekaligus membongkar mekanisme internal model ('black box') menjadi wawasan taktis yang transparan dan dapat dipertanggungjawabkan bagi regulasi.",
    ),
]

for title, desc in points:
    p_t = tf.add_paragraph()
    p_t.text = title
    p_t.font.size = Pt(18)
    p_t.font.bold = True
    p_t.font.color.rgb = C_DARK_NAVY
    p_t.space_after = Pt(4)

    p_d = tf.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(14)
    p_d.font.color.rgb = C_CHARCOAL
    p_d.space_after = Pt(16)


# --- SLIDE 4: DATA, BOUNDARIES & METHODOLOGY ---
slide = prs.slides.add_slide(blank_slide_layout)
add_slide_header(slide, "3. Cakupan Data & Alur Metodologi")

col1 = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(5.5), Inches(4.5))
tf1 = col1.text_frame
tf1.word_wrap = True
p = tf1.paragraphs[0]
p.text = "Karakteristik & Batasan Data"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = C_DARK_NAVY
p.space_after = Pt(12)

data_bullets = [
    "Fokus Kronologis: Menggunakan data historis terkonsolidasi tahun 2015 untuk menangkap karakteristik struktural emisi modern.",
    "Variabel Pemodelan: Polutan gas (SO2, NO2) dan partikulat udara (RSPM/PM10).",
    "Substitusi Proksi: Parameter PM2.5 memiliki tingkat kekosongan tinggi di stasiun daerah, sehingga RSPM ditetapkan sebagai proksi partikulat utama.",
]
for b in data_bullets:
    p_b = tf1.add_paragraph()
    p_b.text = "• " + b
    p_b.font.size = Pt(14)
    p_b.font.color.rgb = C_CHARCOAL
    p_b.space_after = Pt(10)

col2 = slide.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.5), Inches(4.5))
tf2 = col2.text_frame
tf2.word_wrap = True
p = tf2.paragraphs[0]
p.text = "Pipeline Teknis Python"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = C_ACCENT_BLUE
p.space_after = Pt(12)

steps = [
    "1. Validasi Temporal & Enkoding (ISO-8859-1)",
    "2. Imputasi Nilai Kosong via Median Klaster Lokal",
    "3. Rekayasa Fitur Musiman (Ekstraksi Bulan/Kuartal)",
    "4. Pelatihan Model Robust: XGBoost Classifier",
    "5. Ekstraksi Teoretis Game: Interpretasi SHAP",
]
for s in steps:
    p_s = tf2.add_paragraph()
    p_s.text = s
    p_s.font.size = Pt(15)
    p_s.font.bold = True
    p_s.font.color.rgb = C_CHARCOAL
    p_s.space_after = Pt(10)


# --- SLIDE 5: MODEL PERFORMANCE & CAVEATS ---
slide = prs.slides.add_slide(blank_slide_layout)
add_slide_header(slide, "4. Performa Model & Caveat Ketidakseimbangan")

# Metrics summary card
metric_box = slide.shapes.add_textbox(
    Inches(0.8), Inches(2.0), Inches(11.7), Inches(1.0)
)
tf_m = metric_box.text_frame
p_m = tf_m.paragraphs[0]
p_m.text = (
    "Metrik Evaluasi Global:  Akurasi Keseluruhan = 91.4%   |   Macro F1-Score = 76.8%"
)
p_m.font.size = Pt(18)
p_m.font.bold = True
p_m.font.color.rgb = C_WHITE
# Add solid background to the text box for a modern card look
metric_box.fill.solid()
metric_box.fill.fore_color.rgb = C_DARK_NAVY

# Create Performance Table
table_shape = slide.shapes.add_table(
    4, 3, Inches(0.8), Inches(3.4), Inches(11.7), Inches(2.0)
)
table = table_shape.table
table.columns[0].width = Inches(2.5)
table.columns[1].width = Inches(1.5)
table.columns[2].width = Inches(7.7)

headers = ["Kategori Target", "Recall", "Analisis & Evaluasi Kontekstual"]
for idx, h in enumerate(headers):
    cell = table.cell(0, idx)
    cell.text = h
    cell.fill.solid()
    cell.fill.fore_color.rgb = C_ACCENT_BLUE
    p = cell.text_frame.paragraphs[0]
    p.font.bold = True
    p.font.color.rgb = C_WHITE

data_rows = [
    (
        "🔴 TIDAK SEHAT",
        "94.2%",
        "Model sangat peka dan akurat mendeteksi polusi tinggi harian.",
    ),
    ("🟡 SEDANG", "88.5%", "Akurasi stabil pada batas ambang kualitas ambien normal."),
    (
        "🟢 BAIK",
        "47.7%",
        "Rendah. Terjadi under-prediction akibat kelangkaan sampel data bersih.",
    ),
]

for row_idx, row_data in enumerate(data_rows):
    for col_idx, text in enumerate(row_data):
        cell = table.cell(row_idx + 1, col_idx)
        cell.text = text
        p = cell.text_frame.paragraphs[0]
        p.font.size = Pt(13)
        p.font.color.rgb = C_DARK_NAVY

p_warn = slide.shapes.add_textbox(
    Inches(0.8), Inches(6.0), Inches(11.7), Inches(0.8)
).text_frame
p_warn.word_wrap = True
p_w = p_warn.paragraphs[0]
p_w.text = "⚠️ Catatan Kebijakan: Realitas lapangan tahun 2015 didominasi polusi menengah ke atas. Model terbatas dalam mempelajari karakteristik udara yang benar-benar bersih akibat bias sampel (Class Imbalance)."
p_w.font.size = Pt(13)
p_w.font.italic = True
p_w.font.color.rgb = C_CRIMSON


# --- SLIDE 6: GLOBAL FINDINGS (SHAP IMPORTANCE) ---
slide = prs.slides.add_slide(blank_slide_layout)
add_slide_header(slide, "5. Hasil Interpretasi Global (SHAP)")

col1 = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(6.0), Inches(4.5))
tf1 = col1.text_frame
tf1.word_wrap = True
p = tf1.paragraphs[0]
p.text = "Hierarki Faktor Dominan (SHAP Value)"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = C_DARK_NAVY
p.space_after = Pt(12)

factors = [
    (
        "1. RSPM (PM10) [Kontribusi Ekstrem]",
        "Partikulat debu mikro memegang kendali penuh. Kenaikan nilai melampaui batas aman langsung memicu keputusan model ke arah status 'TIDAK SEHAT' secara eksponensial.",
    ),
    (
        "2. NO2 (Nitrogen Dioksida) [Kontribusi Tinggi]",
        "Polutan sekunder terbesar; mengindikasikan kontribusi masif dari sektor transportasi perkotaan dan kepadatan rute lalu lintas komersial.",
    ),
    (
        "3. Tipe Kawasan Industri [Kontribusi Konsisten]",
        "Karakter spasial industri terbukti menyumbang bobot risiko permanen terhadap penurunan indeks kualitas udara.",
    ),
]
for title, desc in factors:
    p_t = tf1.add_paragraph()
    p_t.text = title
    p_t.font.size = Pt(14)
    p_t.font.bold = True
    p_t.font.color.rgb = C_ACCENT_BLUE if "RSPM" in title else C_DARK_NAVY
    p_t.space_after = Pt(2)

    p_d = tf1.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(12)
    p_d.font.color.rgb = C_CHARCOAL
    p_d.space_after = Pt(8)

# Add a text-based visualization representing chart on the right side
col2 = slide.shapes.add_textbox(Inches(7.2), Inches(2.2), Inches(5.3), Inches(4.5))
tf2 = col2.text_frame
tf2.word_wrap = True
p = tf2.paragraphs[0]
p.text = "Ilustrasi Bobot Pengaruh Polutan"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = C_CHARCOAL
p.space_after = Pt(20)

viz = [
    ("RSPM (PM10)", "████████████████████ 82%"),
    ("NO2", "███████████ 45%"),
    ("Kawasan Ind.", "██████ 24%"),
    ("SO2", "█ 4%"),
]
for name, bar in viz:
    p_v = tf2.add_paragraph()
    p_v.text = f"{name:<13} {bar}"
    p_v.font.name = "Consolas"
    p_v.font.size = Pt(14)
    p_v.font.color.rgb = C_CRIMSON if "RSPM" in name else C_DARK_NAVY
    p_v.space_after = Pt(14)


# --- SLIDE 7: LOCAL INTERPRETATION (CASE STUDY) ---
slide = prs.slides.add_slide(blank_slide_layout)
add_slide_header(slide, "6. Interpretasi Lokal: Studi Kasus Riil")

case_box = slide.shapes.add_textbox(Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8))
tf = case_box.text_frame
tf.word_wrap = True

p = tf.paragraphs[0]
p.text = "Lokasi Pengamatan: Stasiun Uluberia, West Bengal (Desember 2015)"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = C_DARK_NAVY
p.space_after = Pt(10)

p2 = tf.add_paragraph()
p2.text = "Hasil Prediksi Model: TIDAK SEHAT (Probabilitas Finansial/Sains: 98.4%)"
p2.font.size = Pt(16)
p2.font.bold = True
p2.font.color.rgb = C_CRIMSON
p2.space_after = Pt(14)

bullets = [
    "Faktor Akselerasi Polusi (Daya Dorong Positif): Nilai riil partikulat RSPM mencapai 161 µg/m³ (di atas batas aman nasional 100) dikombinasikan dengan lonjakan konsentrasi gas NO2 sebesar 61 µg/m³ akibat aktivitas industri hulu setempat.",
    "Faktor Penekan Risiko (Daya Dorong Negatif): Konsentrasi gas SO2 terpantau sangat rendah sehingga memberikan kontribusi penyeimbang minor, namun efeknya kalah dominan dibanding hantaman partikulat.",
    "Kesimpulan Taktis Model: Wilayah ini membutuhkan intervensi struktural langsung pada cerobong pabrik dan jadwal operasional armada logistik berat, bukan sekadar imbauan masker harian kepada publik.",
]
for b in bullets:
    p_b = tf.add_paragraph()
    p_b.text = "• " + b
    p_b.font.size = Pt(14)
    p_b.font.color.rgb = C_CHARCOAL
    p_b.space_after = Pt(12)


# --- SLIDE 8: POLICY IMPLICATIONS ---
slide = prs.slides.add_slide(blank_slide_layout)
add_slide_header(slide, "7. Implikasi Kebijakan & Rekomendasi Taktis")

# 3 key pillar layout
pillars = [
    (
        "Pilar 1: Regulasi Polutan",
        "Fokus alokasi anggaran daerah spesifik pada pemotongan emisi RSPM (PM10) & NO2. Terapkan filter wajib cerobong elektrostatik pabrik dan akselerasi uji emisi gas buang armada logistik.",
    ),
    (
        "Pilar 2: Manajemen Spasial-Temporal",
        "Batasi aktivitas industri berat dan truk kontainer di pusat pemukiman padat selama Kuartal IV (Oktober - Desember) guna memitigasi risiko retensi polutan akibat fenomena inversi suhu musim dingin.",
    ),
    (
        "Pilar 3: Standarisasi Infrastruktur",
        "Modernisasi stasiun pantau daerah. Wajibkan pemasangan sensor partikel halus (PM2.5) terstandardisasi di kawasan dengan karakteristik campuran pemukiman-industri (Industrial/Residential Mix).",
    ),
]

for idx, (title, desc) in enumerate(pillars):
    col = slide.shapes.add_textbox(
        Inches(0.8 + idx * 4.0), Inches(2.2), Inches(3.7), Inches(4.5)
    )
    tf_p = col.text_frame
    tf_p.word_wrap = True

    p_t = tf_p.paragraphs[0]
    p_t.text = title
    p_t.font.size = Pt(16)
    p_t.font.bold = True
    p_t.font.color.rgb = C_DARK_NAVY
    p_t.space_after = Pt(10)

    p_d = tf_p.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(13)
    p_d.font.color.rgb = C_CHARCOAL


# --- SLIDE 9: LIMITATIONS & NEXT STEPS ---
slide = prs.slides.add_slide(blank_slide_layout)
add_slide_header(slide, "8. Keterbatasan Analisis & Rencana Lanjutan")

col1 = slide.shapes.add_textbox(Inches(0.8), Inches(2.2), Inches(5.5), Inches(4.5))
tf1 = col1.text_frame
tf1.word_wrap = True
p = tf1.paragraphs[0]
p.text = "Keterbatasan Model Saat Ini"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = C_CRIMSON
p.space_after = Pt(12)

lim_bullets = [
    "Ketiadaan Variabel Eksogen: Belum mengintegrasikan faktor meteorologi (kecepatan angin, curah hujan, suhu) yang secara ilmiah mengontrol dispersi polutan.",
    "Potensi Target Leakage: Aturan label target diturunkan langsung dari ambang batas RSPM, membuat akurasi model sangat sensitif terhadap variabel tunggal tersebut.",
    "Kekosongan Data Masa Lalu: Batasan pengamatan parsial pada tahun historis 2015.",
]
for b in lim_bullets:
    p_b = tf1.add_paragraph()
    p_b.text = "• " + b
    p_b.font.size = Pt(14)
    p_b.font.color.rgb = C_CHARCOAL
    p_b.space_after = Pt(10)

col2 = slide.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.5), Inches(4.5))
tf2 = col2.text_frame
tf2.word_wrap = True
p = tf2.paragraphs[0]
p.text = "Langkah Strategis Lanjutan"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(12)

next_bullets = [
    "Integrasi API Meteorologi: Menyambungkan sistem input data dengan parameter cuaca real-time dari agensi iklim.",
    "Pembaruan Runtun Waktu: Memperluas ingestion data ke tahun berjalan untuk mengevaluasi efektivitas regulasi emisi jangka panjang.",
    "Penanganan Klasifikasi Langka: Menerapkan algoritma oversampling (SMOTE) guna memperkuat daya deteksi kelas 'BAIK'.",
]
for b in next_bullets:
    p_b = tf2.add_paragraph()
    p_b.text = "• " + b
    p_b.font.size = Pt(14)
    p_b.font.color.rgb = C_CHARCOAL
    p_b.space_after = Pt(10)


# --- SLIDE 10: CLOSING & QA (Dark Theme for Consistency) ---
slide = prs.slides.add_slide(blank_slide_layout)
bg = slide.background
fill = bg.fill
fill.solid()
fill.fore_color.rgb = C_DARK_NAVY

title_box = slide.shapes.add_textbox(
    Inches(1.0), Inches(2.5), Inches(11.333), Inches(2.5)
)
tf = title_box.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Terima Kasih"
p.font.name = "Arial"
p.font.size = Pt(44)
p.font.bold = True
p.font.color.rgb = C_WHITE
p.alignment = PP_ALIGN.CENTER

p2 = tf.add_paragraph()
p2.text = "Data yang Transparan Melahirkan Kebijakan yang Tepat Sasaran"
p2.font.name = "Arial"
p2.font.size = Pt(20)
p2.font.color.rgb = C_ACCENT_BLUE
p2.space_before = Pt(12)
p2.alignment = PP_ALIGN.CENTER

p3 = tf.add_paragraph()
p3.text = "Sesi Tanya & Jawab (Q&A)  |  Kontak Teknis: analyst@env-gov.in"
p3.font.name = "Arial"
p3.font.size = Pt(14)
p3.font.color.rgb = RGBColor(148, 163, 184)
p3.space_before = Pt(40)
p3.alignment = PP_ALIGN.CENTER

# Save the generated presentation
file_path = "Analisis_Kualitas_Udara_India.pptx"
prs.save(file_path)
print(f"File successfully created at: {file_path}")
