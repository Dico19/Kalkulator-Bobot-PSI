# ⚡ PSI Weighting App (Streamlit)
Aplikasi **Streamlit** untuk menghitung **bobot kriteria otomatis** menggunakan metode **PSI (Preference Selection Index)**.  
Cocok untuk kasus pemilihan multi-kriteria berbasis data (tanpa penilaian subjektif/pairwise seperti AHP).

---

## ✨ Fitur Utama
✅ **Upload CSV/XLSX** (edit data langsung di aplikasi)  
✅ **Manual Input** (buat tabel sendiri: jumlah alternatif & kriteria)  
✅ Pilih **kolom Alternatif** & **kolom Kriteria**  
✅ Tentukan tipe kriteria **Benefit / Cost**  
✅ Output lengkap:
- Normalisasi **Rij**
- Rata-rata **R̄j**
- **PV** (Preference Variation)
- **Φ** (Phi)
- **Ψ** (Bobot akhir, total = 1)

✅ **Grafik bobot Ψ**  
✅ **Export Excel** (data raw + normalisasi + hasil PSI)  
✅ **Dashboard ringkasan** hasil terakhir  
✅ UI modern: **Aurora theme + Sidebar Pill Menu**

---

## 🧠 Tentang PSI (Preference Selection Index)
PSI adalah metode pembobotan kriteria **objektif** dari data alternatif.  
PSI melihat variasi nilai antar alternatif untuk menentukan seberapa “informatif” sebuah kriteria → menghasilkan bobot **Ψ**.

### Rumus yang digunakan
**Normalisasi:**
- Benefit:  \`Rij = xij / max(xj)\`
- Cost:     \`Rij = min(xj) / xij\`

**Langkah PSI:**
- \`R̄j = mean(Rij)\`
- \`PVj = Σ (Rij − R̄j)^2\`
- \`Φj = 1 − PVj\`
- \`Ψj = Φj / ΣΦj\`

---

## 🧑‍💻 Developer
*Dicoding*