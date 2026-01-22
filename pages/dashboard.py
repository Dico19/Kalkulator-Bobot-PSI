import streamlit as st
import pandas as pd
from src.psi_core import to_excel_bytes

def _fmt_pct(x: float) -> str:
    return f"{x*100:.2f}%"

def render():
    st.title("📊 Dashboard")
    st.caption("Ringkasan hasil PSI terakhir yang kamu hitung (dari Upload / Manual Input).")

    # ===== ambil hasil terakhir =====
    last = st.session_state.get("last_result", None)
    if not last:
        st.warning("Belum ada hasil PSI. Hitung dulu lewat menu **Upload** atau **Manual Input**.")
        c1, c2 = st.columns(2)
        with c1:
            if st.button("📤 Ke Upload", use_container_width=True):
                st.session_state.page = "Upload"
                st.rerun()
        with c2:
            if st.button("✍️ Manual Input", use_container_width=True):
                st.session_state.page = "Manual Input"
                st.rerun()
        return

    psi = last["psi_result"].copy()
    psi = psi.sort_values("Bobot (Ψ)", ascending=False)
    crit_types = last["crit_types"]
    source = last["source"]

    # ===== KPIs =====
    n_crit = psi.shape[0]
    top_name = psi.index[0]
    top_w = float(psi.iloc[0]["Bobot (Ψ)"])
    top3_sum = float(psi.head(3)["Bobot (Ψ)"].sum()) if n_crit >= 3 else float(psi["Bobot (Ψ)"].sum())

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Sumber Data", "Upload" if source == "upload" else "Manual")
    col2.metric("Jumlah Kriteria", n_crit)
    col3.metric("Bobot Terbesar (Ψ)", _fmt_pct(top_w))
    col4.metric("Akumulasi Top-3", _fmt_pct(top3_sum))

    st.write("")

    # ===== Layout utama =====
    left, right = st.columns([1.15, 0.85], gap="large")

    with left:
        st.subheader("📌 Bobot Kriteria (Ψ)")
        st.dataframe(psi, use_container_width=True)

        st.write("**Grafik Bobot (Ψ)**")
        st.bar_chart(psi["Bobot (Ψ)"])

    with right:
        st.subheader("🧠 Insight Otomatis")

        # Top 3
        top3 = psi.head(3)[["Bobot (Ψ)"]].copy()
        top3["%"] = top3["Bobot (Ψ)"].apply(_fmt_pct)

        st.markdown("**Top 3 Kriteria Dominan**")
        for i, (name, row) in enumerate(top3.iterrows(), start=1):
            t = crit_types.get(name, "benefit")
            st.write(f"**{i}. {name}** — {row['%']}  •  tipe: `{t}`")

        st.write("")

        # Konsentrasi bobot (simple)
        if top3_sum >= 0.60:
            st.info("🔎 Bobot cukup **terkonsentrasi** pada beberapa kriteria (Top-3 ≥ 60%).")
        elif top3_sum >= 0.45:
            st.info("🔎 Bobot **cukup seimbang**, tapi masih ada kriteria dominan.")
        else:
            st.info("🔎 Bobot relatif **merata** antar kriteria.")

        # Gap top1-top2
        if n_crit >= 2:
            gap = float(psi.iloc[0]["Bobot (Ψ)"] - psi.iloc[1]["Bobot (Ψ)"])
            st.write(f"**Selisih Top-1 vs Top-2:** {_fmt_pct(gap)}")
            if gap >= 0.10:
                st.success("✅ Ada satu kriteria yang benar-benar paling menentukan (gap ≥ 10%).")
            elif gap >= 0.05:
                st.warning("⚠️ Dominasi sedang (gap 5–10%).")
            else:
                st.write("ℹ️ Kriteria teratas saling dekat (gap < 5%).")

        st.write("")
        st.subheader("⬇️ Export Ringkas")
        excel_bytes = to_excel_bytes({
            "psi_result_sorted": psi,
            "crit_types": pd.DataFrame({"tipe": pd.Series(crit_types)}),
            "data_raw": last["df_raw"].set_index(last["alt_col"]) if last["alt_col"] in last["df_raw"].columns else last["df_raw"],
            "normalisasi_Rij": last["norm_show"].set_index(last["alt_col"]) if last["alt_col"] in last["norm_show"].columns else last["norm_show"],
        })
        st.download_button(
            "Download Dashboard Pack (XLSX)",
            data=excel_bytes,
            file_name="psi_dashboard_pack.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

        if st.button("🔁 Reset Hasil Terakhir", use_container_width=True):
            st.session_state.pop("last_result", None)
            st.rerun()

    st.markdown("---")
    st.subheader("🔍 Catatan Interpretasi")
    st.write(
        """
- **Ψ (Psi)** menunjukkan bobot kriteria (jumlah total = 1).
- Kriteria dengan **Ψ terbesar** berarti paling berpengaruh berdasarkan variasi data.
- Kalau hasil terasa “aneh”, cek lagi: tipe benefit/cost, skala data, dan nilai ekstrem/outlier.
"""
    )
