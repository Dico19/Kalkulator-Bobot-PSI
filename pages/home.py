import streamlit as st

def render():
    # HERO
    st.markdown(
        """
        <div class="psi-hero">
            <div class="psi-kicker">⚡ PSI Weighting • Bobot Kriteria Otomatis</div>
            <h1 style="margin:10px 0 6px 0;">Bikin Bobot Kriteria Tanpa Ribet</h1>
            <p class="psi-muted" style="margin:0;">
                Upload data atau input manual → pilih benefit/cost → dapatkan bobot Ψ (Psi) lengkap dengan
                tabel normalisasi, R̄j, PV, Φ, dan export Excel.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    colA, colB, colC = st.columns([1.2, 1, 1])

    # QUICK ACTIONS
    with colA:
        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.subheader("🚀 Quick Actions")
        st.write("Mulai cepat dari sini:")

        c1, c2 = st.columns(2)
        with c1:
            if st.button("📤 Ke Upload", use_container_width=True):
                st.session_state.page = "Upload"
                st.rerun()
        with c2:
            if st.button("✍️ Manual Input", use_container_width=True):
                st.session_state.page = "Manual Input"
                st.rerun()

        if st.button("📚 Baca Metodologi", use_container_width=True):
            st.session_state.page = "Metodologi"
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

    # STEPPER
    with colB:
        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.subheader("🧭 Alur Pemakaian")
        st.markdown(
            """
            **1)** Masukkan data (Upload / Manual)  
            **2)** Pilih kolom alternatif & kriteria angka  
            **3)** Set benefit/cost tiap kriteria  
            **4)** Lihat hasil: normalisasi, bobot Ψ + grafik  
            **5)** Download laporan Excel
            """
        )
        st.markdown("</div>", unsafe_allow_html=True)

    # TIPS
    with colC:
        st.markdown('<div class="psi-card">', unsafe_allow_html=True)
        st.subheader("✅ Tips Anti Error")
        st.markdown(
            """
            - Pastikan kolom kriteria **angka murni** (tanpa `Rp`, `GB`, dll)  
            - Jangan ada **nilai kosong**  
            - Kriteria **cost** jangan ada nilai `0` (karena min/x)  
            - Nama alternatif bebas, tapi konsisten
            """
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.write("")
    st.markdown("---")

    # VALUE SECTION
    cL, cR = st.columns([1.05, 1])

    with cL:
        st.subheader("✨ Apa yang kamu dapat?")
        st.markdown(
            """
            - **Bobot kriteria (Ψ)** otomatis dan objektif  
            - Tabel lengkap: **Rij, R̄j, PV, Φ**  
            - Grafik bobot supaya enak dibaca  
            - Export **Excel** untuk laporan  
            """
        )

    with cR:
        st.subheader("🎯 Kapan PSI cocok dipakai?")
        st.markdown(
            """
            PSI cocok saat kamu punya **data alternatif** dan ingin bobot **tanpa subjektivitas**, contoh:
            - Pemilihan laptop / supplier / lokasi
            - Seleksi karyawan/mahasiswa
            - Prioritas program/kegiatan
            """
        )

    st.write("")
    st.info("Kalau kamu baru pertama kali, aku saranin buka menu **Metodologi** dulu, lalu lanjut **Upload**.")
