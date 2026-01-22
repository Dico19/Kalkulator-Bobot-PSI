import streamlit as st
import pandas as pd
from src.psi_core import normalize_psi, psi_weighting, to_excel_bytes, save_last_result


def render():
    st.title("📤 Upload Data")
    st.caption("Upload data (CSV/XLSX) → pilih benefit/cost → hasil normalisasi & bobot Ψ.")

    uploaded = st.file_uploader("Upload CSV atau XLSX", type=["csv", "xlsx"])
    use_sample = st.checkbox("Gunakan contoh (demo)")

    df_raw = None
    if use_sample:
        df_raw = pd.DataFrame({
            "Alternatif": ["A", "B", "C", "D"],
            "Harga": [8000000, 7000000, 9500000, 6500000],
            "RAM": [8, 16, 8, 16],
            "Storage": [256, 512, 512, 256],
            "Battery": [45, 60, 50, 55],
        })
    elif uploaded is not None:
        if uploaded.name.lower().endswith(".csv"):
            df_raw = pd.read_csv(uploaded)
        else:
            df_raw = pd.read_excel(uploaded)

    if df_raw is None:
        st.info("Upload file atau centang contoh data.")
        return

    st.write("Preview data (bisa edit langsung):")
    df_raw = st.data_editor(df_raw, use_container_width=True, num_rows="dynamic")

    st.divider()
    st.subheader("Konfigurasi Kolom")

    cols = list(df_raw.columns)
    alt_col = st.selectbox("Kolom Alternatif", options=cols, index=0)

    candidate_criteria = [c for c in cols if c != alt_col]
    crit_cols = st.multiselect(
        "Pilih kolom Kriteria (angka)",
        options=candidate_criteria,
        default=candidate_criteria
    )
    if not crit_cols:
        st.warning("Pilih minimal 1 kolom kriteria.")
        return

    st.write("Tipe kriteria (benefit/cost):")
    crit_types = {}
    for c in crit_cols:
        crit_types[c] = st.selectbox(f"Tipe '{c}'", ["benefit", "cost"], index=0)

    # ===== numeric validation =====
    df_crit = df_raw[crit_cols].copy()
    for c in crit_cols:
        df_crit[c] = pd.to_numeric(df_crit[c], errors="coerce")

    if df_crit.isna().any().any():
        st.error("Ada nilai kriteria yang bukan angka / kosong. Perbaiki dulu di tabel.")
        return

    # ===== compute =====
    try:
        norm = normalize_psi(df_crit, crit_types)
        result = psi_weighting(norm)
    except Exception as e:
        st.error(f"Error saat menghitung: {e}")
        return

    st.success("✅ Perhitungan PSI berhasil!")

    # ===== show normalisasi =====
    st.write("**Normalisasi (Rij):**")
    norm_show = norm.copy()
    norm_show.insert(0, alt_col, df_raw[alt_col].values)
    st.dataframe(norm_show, use_container_width=True)

    # ===== simpan untuk dashboard =====
    save_last_result(
        st.session_state,
        source="upload",
        alt_col=alt_col,
        df_raw=df_raw,
        norm_show=norm_show,
        psi_result=result,
        crit_types=crit_types
    )

    # ===== show result =====
    st.write("**Tabel PSI (R̄j, PV, Φ, Ψ):**")
    st.dataframe(result, use_container_width=True)

    st.write("**Grafik Bobot (Ψ):**")
    st.bar_chart(result["Bobot (Ψ)"])

    # ===== actions =====
    st.write("")
    c1, c2 = st.columns([1, 1])
    with c1:
        if st.button("📊 Buka Dashboard", use_container_width=True):
            st.session_state.page = "Dashboard"
            st.rerun()

    with c2:
        excel_bytes = to_excel_bytes({
            "data_raw": df_raw.set_index(alt_col),
            "normalisasi_Rij": norm_show.set_index(alt_col),
            "psi_result": result
        })
        st.download_button(
            "⬇️ Download hasil (XLSX)",
            data=excel_bytes,
            file_name="psi_weighting_result.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )
