import streamlit as st


def render():
    st.markdown(
        """
        <div class="psi-hero">
            <div class="psi-kicker">📚 Metodologi • PSI Weighting</div>
            <h1 style="margin:10px 0 6px 0;">Panduan Lengkap: Cara Pakai & Rumus PSI</h1>
            <p class="psi-muted" style="margin:0;">
                Halaman ini dibuat untuk user baru biar paham alur aplikasi: input data → tentukan benefit/cost →
                lihat normalisasi, PV, Φ, dan bobot Ψ → export hasil.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("📤 Mulai dari Upload", use_container_width=True):
            st.session_state.page = "Upload"
            st.rerun()
    with c2:
        if st.button("✍️ Manual Input", use_container_width=True):
            st.session_state.page = "Manual Input"
            st.rerun()
    with c3:
        if st.button("📊 Lihat Dashboard", use_container_width=True):
            st.session_state.page = "Dashboard"
            st.rerun()

    st.write("")
    tab1, tab2, tab3, tab4 = st.tabs(["🧠 Konsep PSI", "🧭 Alur Aplikasi", "📐 Rumus", "🧩 FAQ & Tips"])

    # =========================
    # TAB 1: Konsep PSI
    # =========================
    with tab1:
        st.subheader("Apa itu PSI (Preference Selection Index)?")
        st.write(
            """
PSI adalah metode **pembobotan kriteria secara objektif** yang dihitung langsung dari data alternatif.
PSI cocok saat kamu punya data numerik dan ingin bobot yang **tidak bergantung pada penilaian subjektif** (seperti pairwise AHP).

Intinya: PSI melihat **variasi/penyebaran nilai kriteria** antar alternatif.
Kriteria yang memberikan informasi perbedaan yang jelas cenderung menghasilkan bobot **lebih besar**.
"""
        )

        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.markdown("**Kapan PSI cocok dipakai?**")
        st.markdown(
            """
- Menentukan bobot kriteria dari data (tanpa wawancara/pairwise)
- Dataset alternatif sudah tersedia (laptop, supplier, lokasi, kandidat, dll.)
- Ingin output cepat untuk laporan: **Rij, R̄j, PV, Φ, Ψ**
"""
        )
        st.markdown("</div>", unsafe_allow_html=True)

    # =========================
    # TAB 2: Alur Aplikasi
    # =========================
    with tab2:
        st.subheader("Alur Pemakaian Aplikasi (Step-by-Step)")
        st.markdown(
            """
**Step 1 — Input Data**
- Masuk ke menu **Upload** (CSV/XLSX) atau **Manual Input**
- Format ideal: kolom pertama **Alternatif** (nama item), kolom lain **kriteria angka**

**Step 2 — Pilih Kolom**
- Tentukan kolom mana yang jadi **Alternatif**
- Pilih kolom mana yang jadi **Kriteria** (numerik)

**Step 3 — Set Benefit / Cost**
- **Benefit**: makin besar makin bagus (RAM, Battery, Storage, Nilai, Kecepatan)
- **Cost**: makin kecil makin bagus (Harga, Waktu, Biaya, Konsumsi)

**Step 4 — Hasil Otomatis**
Aplikasi menampilkan:
- Normalisasi **Rij**
- Rata-rata per kriteria **R̄j**
- **PV** (Preference Variation)
- **Φ** (Phi)
- Bobot akhir **Ψ** (jumlah = 1)

**Step 5 — Export**
- Download hasil ke **Excel**
- Dashboard akan menampilkan ringkasan otomatis dari hasil terakhir
"""
        )

        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.markdown("**Contoh Format Data (disarankan)**")
        st.code(
            """Alternatif,Harga,RAM,Storage,Battery
A,8000000,8,256,45
B,7000000,16,512,60
C,9500000,8,512,50
D,6500000,16,256,55
""",
            language="text"
        )
        st.caption("Tips: Pastikan semua kriteria berupa **angka murni** (tanpa 'Rp', 'GB', koma ribuan, dll).")
        st.markdown("</div>", unsafe_allow_html=True)

    # =========================
    # TAB 3: Rumus
    # =========================
    with tab3:
        st.subheader("Rumus yang Dipakai di Aplikasi")
        st.write("Aplikasi ini menggunakan normalisasi sederhana untuk benefit/cost dan menghitung PV–Φ–Ψ.")

        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.markdown("**Normalisasi (Rij)**")
        st.latex(r"R_{ij}=\frac{x_{ij}}{\max(x_j)}\;\;(\text{benefit})")
        st.latex(r"R_{ij}=\frac{\min(x_j)}{x_{ij}}\;\;(\text{cost})")
        st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.markdown("**Rata-rata per Kriteria (R̄j)**")
        st.latex(r"\bar{R}_j=\frac{1}{n}\sum_{i=1}^{n}R_{ij}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.markdown("**Preference Variation (PV) & Phi (Φ)**")
        st.latex(r"PV_j=\sum_{i=1}^{n}(R_{ij}-\bar{R}_j)^2")
        st.latex(r"\Phi_j = 1 - PV_j")
        st.caption("Catatan: Φ dipotong minimum 0 jika ada nilai negatif (untuk menjaga bobot tetap valid).")
        st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.markdown("**Bobot Akhir (Ψ)**")
        st.latex(r"\Psi_j=\frac{\Phi_j}{\sum_{j=1}^{m}\Phi_j}")
        st.caption("Hasil Ψ akan bernilai 0–1 dan totalnya = 1.")
        st.markdown("</div>", unsafe_allow_html=True)

    # =========================
    # TAB 4: FAQ & Tips
    # =========================
    with tab4:
        st.subheader("FAQ (Masalah yang sering terjadi)")

        with st.expander("❓ Kenapa muncul error 'bukan angka / kosong'?"):
            st.write(
                """
Karena kolom kriteria harus numerik. Pastikan:
- Tidak ada teks seperti `8GB`, `Rp7.000.000`, `512 GB`
- Hapus pemisah ribuan titik/koma (gunakan angka murni)
- Tidak ada nilai kosong (NaN)
"""
            )

        with st.expander("❓ Kriteria cost kenapa tidak boleh ada nilai 0?"):
            st.write(
                """
Untuk kriteria cost, normalisasi menggunakan `min(xj) / xij`.
Kalau `xij = 0`, akan terjadi pembagian nol. Solusi:
- Ganti 0 menjadi nilai kecil yang masuk akal (misal 1)
- Atau revisi data (cek sumber data)
"""
            )

        with st.expander("❓ Kok bobot terasa aneh / tidak sesuai feeling?"):
            st.write(
                """
Hal ini biasanya karena:
- Salah memilih benefit/cost
- Ada outlier besar/kecil yang membuat variasi jadi ekstrem
- Skala antar kriteria terlalu jomplang (mis. harga jutaan vs RAM belasan) — PSI tetap bisa, tapi outlier bisa dominan

Saran:
- Cek ulang tipe benefit/cost
- Lihat data ekstrem di tabel input
"""
            )

        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.markdown("**Checklist sebelum hitung** ✅")
        st.markdown(
            """
- [ ] Kolom alternatif sudah benar  
- [ ] Kolom kriteria semuanya angka  
- [ ] Tidak ada nilai kosong  
- [ ] Benefit/cost sudah tepat  
- [ ] Data tidak ada 0 untuk cost  
"""
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.write("")
    st.info("💡 Saran: hitung sekali di **Upload** / **Manual Input**, lalu buka **Dashboard** untuk ringkasan hasil otomatis.")
