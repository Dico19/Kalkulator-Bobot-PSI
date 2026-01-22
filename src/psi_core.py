import io
import numpy as np
import pandas as pd


def normalize_psi(df: pd.DataFrame, crit_types: dict) -> pd.DataFrame:
    """
    Normalisasi PSI:
    - Benefit: Rij = xij / max(xj)
    - Cost   : Rij = min(xj) / xij
    """
    norm = df.copy().astype(float)

    for col in norm.columns:
        x = norm[col].values.astype(float)

        if np.any(np.isnan(x)):
            raise ValueError(f"Kolom '{col}' punya nilai kosong/NaN.")

        if crit_types.get(col) is None:
            raise ValueError(f"Tipe kriteria untuk '{col}' belum ditentukan (benefit/cost).")

        if crit_types[col] == "benefit":
            denom = np.max(x)
            norm[col] = 0.0 if denom == 0 else (x / denom)
        else:  # cost
            if np.any(x == 0):
                raise ValueError(f"Kolom cost '{col}' mengandung 0, tidak bisa dinormalisasi min/x.")
            num = np.min(x)
            norm[col] = num / x

    return norm


def psi_weighting(norm: pd.DataFrame) -> pd.DataFrame:
    """
    PSI:
    1) Rbar_j = mean(Rij)
    2) PV_j = sum_i (Rij - Rbar_j)^2
    3) Phi_j = 1 - PV_j
    4) Psi_j = Phi_j / sum(Phi_j)
    """
    rbar = norm.mean(axis=0)
    pv = ((norm - rbar) ** 2).sum(axis=0)

    # Phi = 1 - PV (umum dipakai di banyak referensi PSI)
    phi = (1 - pv).clip(lower=0)

    phi_sum = phi.sum()
    if phi_sum == 0:
        # fallback: semua phi 0 => bobot merata
        psi = pd.Series([1 / norm.shape[1]] * norm.shape[1], index=norm.columns)
    else:
        psi = phi / phi_sum

    return pd.DataFrame(
        {
            "Rbar (R̄j)": rbar,
            "PV": pv,
            "Phi (Φ)": phi,
            "Bobot (Ψ)": psi,
        }
    )


def to_excel_bytes(sheets: dict) -> bytes:
    """
    Export multi-sheet xlsx (bytes) untuk st.download_button
    sheets: {"sheet_name": dataframe, ...}
    """
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        for name, data in sheets.items():
            # pastikan selalu DataFrame
            if isinstance(data, pd.Series):
                data = data.to_frame()
            data.to_excel(writer, sheet_name=str(name)[:31], index=True)  # batas nama sheet Excel 31 char
    return output.getvalue()


# =========================
# DASHBOARD HELPERS
# =========================
def save_last_result(
    session_state,
    *,
    source: str,
    alt_col: str,
    df_raw: pd.DataFrame,
    norm_show: pd.DataFrame,
    psi_result: pd.DataFrame,
    crit_types: dict,
):
    """
    Simpan hasil PSI terakhir ke session_state agar Dashboard bisa menampilkan ringkasan.

    source: "upload" / "manual"
    alt_col: nama kolom alternatif (label)
    df_raw: dataframe input asli
    norm_show: dataframe normalisasi yang sudah disisipkan kolom alternatif
    psi_result: dataframe hasil PSI (Rbar, PV, Phi, Bobot)
    crit_types: dict {kolom_kriteria: "benefit"/"cost"}
    """
    session_state["last_result"] = {
        "source": source,
        "alt_col": alt_col,
        "df_raw": df_raw.copy(),
        "norm_show": norm_show.copy(),
        "psi_result": psi_result.copy(),
        "crit_types": dict(crit_types),
    }


def get_last_result(session_state):
    """Ambil hasil PSI terakhir (atau None)."""
    return session_state.get("last_result", None)


def clear_last_result(session_state):
    """Hapus hasil PSI terakhir dari session_state."""
    if "last_result" in session_state:
        del session_state["last_result"]
