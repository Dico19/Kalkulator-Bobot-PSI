import streamlit as st
from src.ui_style import apply_global_style

from pages import home, upload, manual_input, dashboard, methodology

st.set_page_config(page_title="PSI Weighting App", layout="wide")
apply_global_style()

# label tampilan (pakai ikon di teks, nanti bullet kita hide)
MENU = [
    ("Home", "🏠  Home"),
    ("Upload", "📤  Upload"),
    ("Manual Input", "✍️  Manual Input"),
    ("Dashboard", "📊  Dashboard"),
    ("Metodologi", "📚  Metodologi"),
]

NAME_BY_LABEL = {label: name for name, label in MENU}
LABEL_BY_NAME = {name: label for name, label in MENU}

if "page" not in st.session_state:
    st.session_state.page = "Home"

with st.sidebar:
    st.markdown(
        """
        <div class="psi-badge">
            <div class="psi-dot"></div>
            <div>
                <div class="psi-title">PSI Weighting App</div>
                <div class="psi-subtitle">Bobot kriteria otomatis</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    current_label = LABEL_BY_NAME.get(st.session_state.page, MENU[0][1])

    selected_label = st.radio(
        "Menu",
        [lbl for _, lbl in MENU],
        index=[lbl for _, lbl in MENU].index(current_label),
        key="sidebar_menu",
        label_visibility="collapsed",
    )

    selected_page = NAME_BY_LABEL[selected_label]
    if selected_page != st.session_state.page:
        st.session_state.page = selected_page
        st.rerun()

    st.markdown(
        """
        <div class="psi-footer">
            <b>Tips:</b> Hitung dulu di <b>Upload</b> / <b>Manual Input</b>, lalu cek <b>Dashboard</b> untuk ringkasan.
        </div>
        """,
        unsafe_allow_html=True
    )

# Router
page = st.session_state.page
if page == "Home":
    home.render()
elif page == "Upload":
    upload.render()
elif page == "Manual Input":
    manual_input.render()
elif page == "Dashboard":
    dashboard.render()
elif page == "Metodologi":
    methodology.render()
else:
    home.render()
