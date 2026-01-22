import streamlit as st
import pandas as pd
from src.psi_core import normalize_psi, psi_weighting, to_excel_bytes, save_last_result


def render():
    st.title("✍️ Manual Input")
    st.caption("Buat tabel sendiri tanpa upload file → hitung PSI → simpan hasil untuk Dashboard.")

    st.write("Atur jumlah alternatif & kriteria:")
    c1, c2 = st.columns(2)
    n_alt = c1.number_input("Jumlah alternatif", 2, 50, 4)
    n_crit = c2.number_input("Jumlah kriteria", 1, 20, 4)

    st.divider()
    st.subheader("Buat Tabel")

    # template awal
    alt_names = [f"A{i+1}" for i in range(int(n_alt))]
    crit_names = [f"Kriteria_{j+1}" for j in range(int(n_crit))]

    df = pd.DataFrame({"Alternatif": alt_names})
    for c in crit_names:
        df[c] = 0.0

    st.write("Isi nilai kriteria (angka murni, tanpa Rp/GB):")
    df = st.data_editor(df, use_container_width=True, num_rows="fixed")

    st.divider()
    st.subheader("Tipe Kriteria (benefit/cost)")

    crit_types = {}
    for c in crit_names:
        crit_types[c] = st.selectbox(
            f"Tipe '{c}'",
            ["benefit", "cost"],
            index=0,
            help="benefit: makin besar makin bagus, cost: makin kecil makin bagus"
        )

    st.divider()
    st.subheader("Hasil PSI")

    # numeric validation
    df_crit = df[crit_names].copy()
    for c in crit_names:
        df_crit[c] = pd.to_numeric(df_crit[c], errors="coerce")

    if df_crit.isna().any().any():
        st.error("Ada nilai bukan angka / kosong. Perbaiki dulu.")
        return

    try:
        norm = normalize_psi(df_crit, crit_types)
        result = psi_weighting(norm)
    except Exception as e:
        st.error(f"Error: {e}")
        return

    st.success("✅ Perhitungan PSI berhasil!")

    st.write("**Normalisasi (Rij):**")
    norm_show = norm.copy()
    norm_show.insert(0, "Alternatif", df["Alternatif"].values)
    st.dataframe(norm_show, use_container_width=True)

    # simpan untuk dashboard
    save_last_result(
        st.session_state,
        source="manual",
        alt_col="Alternatif",
        df_raw=df,
        norm_show=norm_show,
        psi_result=result,
        crit_types=crit_types
    )

    st.write("**Tabel PSI (R̄j, PV, Φ, Ψ):**")
    st.dataframe(result, use_container_width=True)

    st.write("**Grafik Bobot (Ψ):**")
    st.bar_chart(result["Bobot (Ψ)"])

    st.write("")
    a1, a2 = st.columns([1, 1])

    with a1:
        if st.button("📊 Buka Dashboard", use_container_width=True):
            st.session_state.page = "Dashboard"
            st.rerun()

    with a2:
        excel_bytes = to_excel_bytes({
            "data_raw": df.set_index("Alternatif"),
            "normalisasi_Rij": norm_show.set_index("Alternatif"),
            "psi_result": result
        })
        st.download_button(
            "⬇️ Download hasil (XLSX)",
            data=excel_bytes,
            file_name="psi_manual_result.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )
