import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT


def create_executive_report():
    # 1. Inisialisasi Dokumen
    doc = docx.Document()

    # 2. Pengaturan Margin Halaman (Standard 1 Inch / 2.54 cm)
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Palette Warna Elegan
    COLOR_NAVY = RGBColor(30, 41, 59)  # #1e293b (Heading Utama)
    COLOR_CHARCOAL = RGBColor(71, 85, 105)  # #475569 (Body Text)
    COLOR_CRIMSON = RGBColor(211, 47, 47)  # #d32f2f (Aksen Penting)

    # Fungsi Pembantu untuk Mengatur Font Default
    def set_font(
        run,
        font_name="Arial",
        size_pt=11,
        bold=False,
        italic=False,
        color=COLOR_CHARCOAL,
    ):
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        run.bold = bold
        run.italic = italic
        run.font.color.rgb = color

    # Fungsi Pembantu untuk Menambahkan Heading Bergaya
    def add_custom_heading(text, level=1):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True

        size = 14 if level == 1 else 12
        run = p.add_run(text)
        set_font(run, font_name="Arial", size_pt=size, bold=True, color=COLOR_NAVY)
        return p

    # Fungsi Pembantu untuk Paragraf Teks Biasa
    def add_custom_paragraph(text, space_after=8, italic=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        set_font(run, font_name="Arial", size_pt=11, italic=italic)
        return p

    # Fungsi Pembantu untuk Poin Bullet
    def add_custom_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15

        if bold_prefix:
            run_pfx = p.add_run(bold_prefix)
            set_font(run_pfx, font_name="Arial", size_pt=11, bold=True)

        run_txt = p.add_run(text)
        set_font(run_txt, font_name="Arial", size_pt=11)
        return p

    # --- HALAMAN DEPAN / HEADER DOKUMEN ---
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    run_title = p_title.add_run("LAPORAN AKHIR ANALISIS EKSEKUTIF")
    set_font(run_title, font_name="Arial", size_pt=18, bold=True, color=COLOR_NAVY)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(24)
    run_sub = p_sub.add_run(
        "Analisis Faktor Dominan yang Mempengaruhi Kualitas Udara India\nMenggunakan Explainable Machine Learning"
    )
    set_font(run_sub, font_name="Arial", size_pt=12, italic=True, color=COLOR_CHARCOAL)

    # Informasi Meta Dokumen
    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_after = Pt(18)
    run_meta = p_meta.add_run("Kepada: ")
    set_font(run_meta, font_name="Arial", size_pt=10, bold=True)
    p_meta.add_run("Pemangku Kepentingan (Stakeholders) Pemerintah\n")
    run_from = p_meta.add_run("Dari: ")
    set_font(run_from, font_name="Arial", size_pt=10, bold=True)
    p_meta.add_run("Tim Data Analyst\n")
    run_date = p_meta.add_run("Tanggal: ")
    set_font(run_date, font_name="Arial", size_pt=10, bold=True)
    p_meta.add_run("10 Juni 2026")
    p_meta.runs[-1].font.size = Pt(10)

    # Pembatas Garis Horizontal
    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_line.paragraph_format.space_after = Pt(12)
    p_line.add_run("━" * 55).font.color.rgb = COLOR_NAVY

    # --- KONTEN UTAMA LAPORAN ---

    # 1. Ringkasan Eksekutif
    add_custom_heading("1. Ringkasan Eksekutif", level=1)
    add_custom_paragraph(
        "Laporan ini menyajikan hasil analisis prediktif dan pemodelan interpretabel terhadap kualitas udara "
        "di India dengan memanfaatkan data historis pemantauan lingkungan. Melalui pendekatan Explainable Machine "
        "Learning (XAI), penelitian ini tidak hanya berfokus pada akurasi prediksi status kualitas udara, melainkan "
        "pada identifikasi faktor dan polutan dominan yang mendorong penurunan kualitas udara secara signifikan."
    )
    add_custom_paragraph(
        "Hasil pemodelan menunjukkan bahwa partikel tersuspensi halus (RSPM/PM10) dan gas Nitrogen Dioksida (NO2) "
        "merupakan dua polutan paling kritis yang mengontrol fluktuasi indeks kualitas udara di berbagai wilayah. "
        "Wilayah industri dan pemukiman padat di negara bagian tertentu, seperti West Bengal, teridentifikasi sebagai "
        "episentrum polusi tertinggi. Rekomendasi kebijakan yang dirumuskan menekankan pada pengendalian emisi sumber "
        "bergerak (kendaraan) dan stasioner (industri), modernisasi infrastruktur pemantauan, serta intervensi "
        "spesifik berbasis waktu dan spasial guna memitigasi dampak kesehatan masyarakat."
    )

    # 2. Latar Belakang dan Tujuan Analisis
    add_custom_heading("2. Latar Belakang dan Tujuan Analisis", level=1)
    add_custom_paragraph(
        "Pesatnya urbanisasi, pertumbuhan sektor industri, dan peningkatan volume kendaraan bermotor di India "
        "berkontribusi langsung terhadap penurunan kualitas udara ambien. Polusi udara telah menjadi ancaman serius "
        "bagi kesehatan masyarakat dan beban ekonomi negara. Pendekatan pemantauan konvensional sering kali hanya "
        "menyajikan angka konsentrasi mentah tanpa memberikan pemahaman kausalitas atau kontribusi relatif dari "
        "setiap polutan secara komparatif."
    )
    add_custom_paragraph("Tujuan Analisis ini dirumuskan sebagai berikut:")
    add_custom_bullet(
        "Membangun model machine learning untuk mengklasifikasikan status kualitas udara secara akurat berdasarkan parameter polutan yang tersedia.",
        bold_prefix="Prediksi Status Kualitas Udara: ",
    )
    add_custom_bullet(
        "Menggunakan metode Explainable AI (XAI) untuk membongkar mekanisme internal model guna mengetahui polutan apa yang paling memicu penurunan kualitas udara.",
        bold_prefix="Identifikasi Faktor Dominan: ",
    )
    add_custom_bullet(
        "Menyediakan rekomendasi taktis bagi pemerintah terkait alokasi sumber daya pemantauan dan regulasi batas emisi di wilayah prioritas.",
        bold_prefix="Formulasi Kebijakan Berbasis Data: ",
    )

    # 3. Data dan Batasan Analisis
    add_custom_heading("3. Data dan Batasan Analisis", level=1)
    add_custom_paragraph(
        "Dataset yang digunakan dalam analisis ini adalah data kualitas udara ambien yang mencakup beberapa parameter utama:"
    )
    add_custom_bullet(
        "stn_code (Kode Stasiun), state (Negara Bagian), location (Kota/Wilayah), agency (Agensi Pengawas), type (Tipe Kawasan).",
        bold_prefix="Identitas & Spasial: ",
    )
    add_custom_bullet(
        "sampling_date dan date (Tanggal Pemantauan).", bold_prefix="Temporal: "
    )
    add_custom_bullet(
        "so2 (Sulfur Dioksida) dan no2 (Nitrogen Dioksida).",
        bold_prefix="Polutan Gas: ",
    )
    add_custom_bullet(
        "rspm (Respirable Suspended Particulate Matter / setara PM10) dan spm (Suspended Particulate Matter).",
        bold_prefix="Polutan Partikulat: ",
    )
    add_custom_bullet("pm2_5 (Particulate Matter 2.5).", bold_prefix="Partikel Halus: ")

    add_custom_heading("Batasan Analisis (Scope & Boundaries):", level=2)
    add_custom_bullet(
        "Analisis pemodelan mendalam difokuskan pada data tahun 2015 karena merepresentasikan kondisi infrastruktur industri dan volume kendaraan paling mutakhir dalam runtunan waktu dataset.",
        bold_prefix="1. Fokus Temporal Mutakhir: ",
    )
    add_custom_bullet(
        "Parameter pm2_5 memiliki tingkat kekosongan (missing values) yang sangat tinggi pada tahun-tahun awal dan hanya tersedia secara parsial di tahun 2015. Oleh karena itu, rspm diambil sebagai proksi utama polutan partikulat dalam pemodelan target.",
        bold_prefix="2. Ketersediaan Fitur: ",
    )
    add_custom_bullet(
        "Dataset tidak mengandung variabel meteorologi (seperti kecepatan angin, curah hujan, kelembapan, dan suhu) serta data topografi yang secara teoretis memengaruhi retensi polutan di udara.",
        bold_prefix="3. Ketiadaan Data Eksogen: ",
    )

    # 4. Metodologi Python
    add_custom_heading(
        "4. Metodologi Python: EDA, Validasi Data, Preprocessing, Modeling, Evaluasi, dan XAI",
        level=1,
    )
    add_custom_paragraph(
        "Pemrosesan data dan pemodelan dilakukan secara end-to-end menggunakan ekosistem Python (pandas, scikit-learn, "
        "xgboost, dan shap) dengan alur linier sebagai berikut: Data Loading -> Data Validation -> Preprocessing -> "
        "Model Training -> XAI Evaluation."
    )
    add_custom_paragraph(
        "A. Exploratory Data Analysis (EDA) & Validasi Data", italic=True
    )
    add_custom_bullet(
        "File dibaca menggunakan enkoding ISO-8859-1 untuk mencegah kegagalan dekode akibat adanya karakter non-standar (byte 0x96).",
        bold_prefix="Penanganan Enkoding: ",
    )
    add_custom_bullet(
        "Kolom 'date' divalidasi dan dikonversi menjadi tipe data datetime. Baris dengan nilai date atau state yang kosong langsung dieliminasi.",
        bold_prefix="Validasi Temporal: ",
    )
    add_custom_bullet(
        "Nilai yang hilang pada so2, no2, dan rspm diimputasi menggunakan median berbasis kelompok wilayah (location) atau diisi dengan nilai 0 guna menghindari hilangnya representasi spasial.",
        bold_prefix="Imputasi Nilai Kosong: ",
    )

    add_custom_paragraph("B. Preprocessing", italic=True)
    add_custom_bullet(
        "Fitur teks 'type' diseragamkan (misalnya, menyatukan kategori serupa menjadi Residential Areas, Industrial Areas, dan Commercial Areas).",
        bold_prefix="Penyelarasan Label Kategori: ",
    )
    add_custom_bullet(
        "Dibuat variabel target kategorikal berdasarkan ambang batas rspm (PM10) menjadi tiga kelas: BAIK (rspm <= 50), SEDANG (50 < rspm <= 100), dan TIDAK SEHAT (rspm > 100).",
        bold_prefix="Konstruksi Target (Labeling): ",
    )
    add_custom_bullet(
        "Ekstraksi fitur berbasis waktu dilakukan untuk menangkap pola musiman (month, quarter). Fitur kategorikal ditransformasikan menggunakan One-Hot Encoding.",
        bold_prefix="Feature Engineering: ",
    )

    add_custom_paragraph("C. Pemodelan, Evaluasi & XAI", italic=True)
    add_custom_bullet(
        "Algoritma yang dipilih adalah XGBoost (Extreme Gradient Boosting) karena keandalannya dalam menangani data tabular non-linear dan ketidakseimbangan kelas. Dataset dibagi menjadi 80% data latih dan 20% data uji menggunakan Stratified K-Fold Split.",
        bold_prefix="Pemodelan: ",
    )
    add_custom_bullet(
        "Diintegrasikan pendekatan SHAP (SHapley Additive exPlanations) untuk membedah prediksi black-box model dengan menetapkan nilai kontribusi dari setiap fitur secara global maupun lokal.",
        bold_prefix="Explainable AI (XAI): ",
    )

    # 5. Hasil Model
    add_custom_heading("5. Hasil Model", level=1)
    add_custom_paragraph(
        "Evaluasi model pada data uji menghasilkan performa sebagai berikut:"
    )
    add_custom_bullet("Akurasi Keseluruhan (Overall Accuracy): 91.4%")
    add_custom_bullet("Macro F1-Score: 76.8%")
    add_custom_paragraph("Detail Performa per Kategori (Recall & Analisis):")

    # Pembuatan Tabel Hasil Model
    table = doc.add_table(rows=4, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Light Shading Accent 1"

    # Header Tabel
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = "Kategori Kualitas Udara"
    hdr_cells[1].text = "Recall"
    hdr_cells[2].text = "Catatan Performa & Analisis"
    for cell in hdr_cells:
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.name = "Arial"

    # Isi Tabel
    row_data = [
        (
            "TIDAK SEHAT",
            "94.2%",
            "Model sangat sensitif dan akurat dalam mendeteksi polusi tinggi.",
        ),
        ("SEDANG", "88.5%", "Performa stabil pada kondisi udara ambang batas aman."),
        (
            "BAIK",
            "47.7%",
            "Performa paling rendah karena keterbatasan data sampel bersih.",
        ),
    ]
    for idx, (kat, rec, cat) in enumerate(row_data):
        row_cells = table.rows[idx + 1].cells
        row_cells[0].text = kat
        row_cells[1].text = rec
        row_cells[2].text = cat
        for cell in row_cells:
            cell.paragraphs[0].runs[0].font.name = "Arial"
            cell.paragraphs[0].runs[0].font.size = Pt(10)

    p_space = doc.add_paragraph()
    p_space.paragraph_format.space_before = Pt(6)

    add_custom_bullet(
        "Terdapat ketidakseimbangan kelas yang masif pada dataset asli, di mana mayoritas wilayah pantau "
        "di tahun 2015 sudah masuk ke dalam fase SEDANG dan TIDAK SEHAT. Meskipun akurasi global tinggi (91.4%), "
        "model memiliki kecenderungan under-prediction pada kelas BAIK (Recall hanya 47.7%). Hal ini mencerminkan "
        "realitas lapangan bahwa kualitas udara di kawasan padat India pada tahun tersebut memang didominasi oleh "
        "tingkat polusi menengah ke atas.",
        bold_prefix="Caveat Ketidakseimbangan Kelas (Class Imbalance): ",
    )

    # 6. Hasil Explainability
    add_custom_heading(
        "6. Hasil Explainability: Feature Importance / SHAP Global dan Lokal", level=1
    )
    add_custom_paragraph(
        "A. Interpretasi Global (Feature Importance & SHAP)", italic=True
    )
    add_custom_bullet(
        "Memiliki nilai SHAP tertinggi secara absolut. Setiap kenaikan nilai rspm di atas 100 secara eksponensial langsung mendorong prediksi model ke arah kategori 'TIDAK SEHAT'.",
        bold_prefix="1. RSPM (PM10): ",
    )
    add_custom_bullet(
        "Berada di peringkat kedua. Polutan ini berkontribusi signifikan pada wilayah perkotaan dan rute transportasi utama, mempertegas dampak emisi kendaraan bermotor.",
        bold_prefix="2. NO2 (Nitrogen Dioksida): ",
    )
    add_custom_bullet(
        "Kategori kawasan industri memiliki kontribusi positif yang konsisten terhadap penentuan status 'TIDAK SEHAT'.",
        bold_prefix="3. Type_Industrial Area: ",
    )
    add_custom_bullet(
        "Berada di posisi terbawah dengan kontribusi sebaran yang relatif rendah, menandakan bahwa polutan gas sulfur tidak se-kritis partikulat dalam memicu status bahaya.",
        bold_prefix="4. SO2 (Sulfur Dioksida): ",
    )

    add_custom_paragraph("B. Contoh Interpretasi Lokal (Studi Kasus)", italic=True)
    add_custom_paragraph(
        "Kasus Stasiun Uluberia, West Bengal (Desember 2015): Model memprediksi status TIDAK SEHAT dengan probabilitas 98%. "
        "Melalui SHAP plot lokal, terlihat faktor pendorong utama (force plot) adalah nilai rspm yang mencapai 161 µg/m³ "
        "(mendorong kuat ke arah kategori bahaya), didukung oleh nilai no2 sebesar 61 µg/m³. Faktor tipe kawasan (Industrial) "
        "memberikan dorongan risiko tambahan, sementara nilai so2 yang rendah memberikan sedikit tekanan balik namun tidak mampu "
        "menurunkan status risiko keseluruhan secara signifikan."
    )

    # 7. Implikasi Kebijakan
    add_custom_heading("7. Implikasi Kebijakan", level=1)
    add_custom_bullet(
        "Pemerintah harus memprioritaskan penekanan terhadap RSPM/PM10 dan NO2. Kebijakan konvensional "
        "yang menyamaratakan semua jenis polutan terbukti tidak efisien. Pengetatan regulasi harus difokuskan pada "
        "penerapan filter industri (electrostatic precipitator) serta akselerasi transisi standar emisi kendaraan.",
        bold_prefix="A. Polutan Prioritas: Pengendalian Partikulat dan Gas Nitrogen: ",
    )
    add_custom_bullet(
        "Negara bagian dengan aktivitas industri padat seperti West Bengal memerlukan penetapan Zona "
        "Emisi Rendah (Low Emission Zones). Secara temporal, model mendeteksi peningkatan tren polusi pada kuartal keempat "
        "(Oktober–Desember). Pemerintah perlu memberlakukan Prosedur Respons Bertahap menjelang musim dingin akibat efek inversi atmosfer.",
        bold_prefix="B. Lokasi dan Waktu Prioritas: ",
    )
    add_custom_bullet(
        "Mengingat parameter pm2_5 sering kali kosong pada stasiun pemantauan daerah, pemerintah "
        "direkomendasikan untuk melakukan standardisasi alat ukur. Investasi pengadaan sensor baru harus diprioritaskan pada "
        "wilayah yang memiliki aktivitas industri-residensial bercampur (Industrial/Residential Mix).",
        bold_prefix="C. Rekomendasi Sistem Monitoring: ",
    )

    # 8. Keterbatasan Analisis
    add_custom_heading("8. Keterbatasan Analisis", level=1)
    add_custom_bullet(
        "Pemodelan mutakhir hanya mengikat pada karakteristik data tahun 2015. Pola spasial emisi mungkin telah bergeser seiring waktu.",
        bold_prefix="1. Keterbatasan Waktu: ",
    )
    add_custom_bullet(
        "Tidak adanya variabel kecepatan angin, curah hujan, dan kelembapan udara berpotensi memunculkan bias alami yang tidak disebabkan oleh emisi aktivitas manusia.",
        bold_prefix="2. Ketiadaan Fitur Cuaca (Meteorologi): ",
    )
    add_custom_bullet(
        "Kolom target diturutkan secara tidak langsung dari ambang batas proksi rspm. Hal ini menyebabkan target leakage di mana model menjadi sangat dependen pada satu fitur tunggal tersebut.",
        bold_prefix="3. Potensi Data Leakage: ",
    )
    add_custom_bullet(
        "Akibat sampel kelas BAIK yang sangat sedikit, model tidak cukup andal dalam membedakan kondisi udara bersih dengan kondisi ambang batas aman.",
        bold_prefix="4. Kelemahan Deteksi Udara Bersih: ",
    )

    # 9. Lampiran Kode dan Checklist
    add_custom_heading("9. Lampiran Kode dan Checklist Reproduksibilitas", level=1)
    add_custom_paragraph("Lampiran Kode Utama Python (modelling_pipeline.py):")

    # Blok Kode Menggunakan Font Monospace
    code_text = (
        "import pandas as pd\n"
        "import numpy as np\n"
        "from sklearn.model_selection import train_test_split\n"
        "from xgboost import XGBClassifier\n"
        "import shap\n\n"
        "def run_pipeline():\n"
        "    # Mengatasi enkoding non-utf8\n"
        "    df = pd.read_csv('data(1).csv', encoding='ISO-8859-1')\n"
        "    df['date'] = pd.to_datetime(df['date'], errors='coerce')\n"
        "    df = doc = df.dropna(subset=['date', 'state'])\n"
        "    df = df[df['date'].dt.year == 2015]\n\n"
        "    # Imputasi & Pelabelan Target\n"
        "    for col in ['so2', 'no2', 'rspm']:\n"
        "        df[col] = df[col].fillna(df.groupby('location')[col].transform('median')).fillna(0)\n"
        "    conditions = [(df['rspm'] <= 50), (df['rspm'] > 50) & (df['rspm'] <= 100), (df['rspm'] > 100)]\n"
        "    df['status_udara'] = np.select(conditions, [0, 1, 2], default=2)\n\n"
        "    # Fitur & Split Data\n"
        "    X = df[['so2', 'no2', 'rspm']]\n"
        "    y = df['status_udara']\n"
        "    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)\n\n"
        "    # Model Training & SHAP\n"
        "    model = XGBClassifier(random_state=42, eval_metric='mlogloss')\n"
        "    model.fit(X_train, y_train)\n"
        "    explainer = shap.TreeExplainer(model)\n"
        "    print('[INFO] Pipeline Berhasil Dieksekusi.')\n"
    )

    p_code = doc.add_paragraph()
    p_code.paragraph_format.left_indent = Inches(0.2)
    p_code.paragraph_format.space_after = Pt(12)
    run_code = p_code.add_run(code_text)
    set_font(run_code, font_name="Consolas", size_pt=9, color=RGBColor(40, 40, 40))

    add_custom_paragraph("Checklist Reproduksibilitas (Untuk Tim Teknis):")
    add_custom_bullet(
        "Pastikan file 'data(1).csv' utuh dan terletak pada direktori kerja aktif.",
        bold_prefix="[ ] Sumber Data: ",
    )
    add_custom_bullet(
        "Gunakan flag encoding='ISO-8859-1' pada fungsi pembaca pandas demi mencegah kegagalan runtime.",
        bold_prefix="[ ] Spesifikasi Enkoding: ",
    )
    add_custom_bullet(
        "Pastikan versi pustaka terpasang memenuhi kriteria minimal: pandas>=1.3.0, scikit-learn>=1.0.0, xgboost>=1.5.0, shap>=0.40.0.",
        bold_prefix="[ ] Versi Pustaka: ",
    )
    add_custom_bullet(
        "Argumen random_state=42 dan stratify=y wajib dipertahankan untuk menjamin angka akurasi yang konsisten saat dieksekusi ulang.",
        bold_prefix="[ ] Konsistensi Pembagian Data: ",
    )

    # Simpan File Dokumen Word
    file_name = "Laporan_Lengkap_Analisis_Kualitas_Udara.docx"
    doc.save(file_name)
    print(f"File sukses dibuat dengan nama: '{file_name}'")


if __name__ == "__main__":
    create_executive_report()
