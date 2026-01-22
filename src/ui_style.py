import streamlit as st

def apply_global_style():
    st.markdown(
        """
        <style>
        /* ===== Background Theme (Aurora Teal) ===== */
        .stApp {
            background:
                radial-gradient(1000px circle at 18% 15%, rgba(0, 255, 214, 0.18), transparent 45%),
                radial-gradient(900px circle at 70% 20%, rgba(0, 140, 255, 0.18), transparent 48%),
                radial-gradient(900px circle at 40% 75%, rgba(125, 0, 255, 0.12), transparent 45%),
                linear-gradient(180deg, #05080F 0%, #040716 55%, #030513 100%);
        }

        /* ===== Sidebar ===== */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(10, 14, 26, 0.94) 0%, rgba(6, 10, 20, 0.94) 100%);
            border-right: 1px solid rgba(255,255,255,0.08);
        }
        section[data-testid="stSidebar"] .stSidebarContent {
            padding: 18px 14px 14px 14px;
        }

        /* ===== Top badge ===== */
        .psi-badge {
            display:flex; gap:10px; align-items:center;
            padding:14px 14px;
            border-radius: 18px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.10);
            backdrop-filter: blur(10px);
            margin-bottom: 14px;
            position: relative;
            overflow: hidden;
        }
        .psi-badge:before{
            content:"";
            position:absolute; inset:-2px;
            background: radial-gradient(500px circle at 15% 25%, rgba(0,255,214,0.18), transparent 55%),
                        radial-gradient(500px circle at 85% 35%, rgba(0,140,255,0.14), transparent 55%);
            opacity: 0.9;
            pointer-events:none;
        }
        .psi-dot {
            width:10px; height:10px; border-radius:999px;
            background: #00FFD6;
            box-shadow: 0 0 16px rgba(0,255,214,0.70);
            flex: 0 0 auto;
            position: relative;
            z-index: 2;
        }
        .psi-title { font-weight: 800; font-size: 14px; color: rgba(255,255,255,0.92); position:relative; z-index:2; }
        .psi-subtitle { margin-top:2px; font-size: 11px; color: rgba(255,255,255,0.60); position:relative; z-index:2; }

        /* ===== (Optional) Custom Link Menu (if you ever use <a>) ===== */
        .psi-menu { display:flex; flex-direction:column; gap:10px; margin-top: 6px; }

        a.psi-item {
            display:flex;
            align-items:center;
            gap:10px;
            padding: 12px 12px;
            border-radius: 16px;
            text-decoration:none !important;
            border: 1px solid rgba(255,255,255,0.09);
            background: rgba(255,255,255,0.045);
            transition: 0.18s ease;
        }
        a.psi-item:hover{
            transform: translateY(-1px);
            background: rgba(255,255,255,0.065);
            border-color: rgba(255,255,255,0.14);
        }

        .psi-ico{
            width: 28px;
            height: 28px;
            display:flex;
            align-items:center;
            justify-content:center;
            border-radius: 10px;
            background: rgba(255,255,255,0.06);
            border: 1px solid rgba(255,255,255,0.10);
            font-size: 14px;
            flex: 0 0 auto;
        }

        .psi-label{
            font-weight: 650;
            color: rgba(255,255,255,0.88);
            letter-spacing: 0.2px;
        }

        .psi-active{
            background: linear-gradient(90deg,
                rgba(0,255,214,0.20),
                rgba(0,140,255,0.10),
                rgba(255,255,255,0.05)
            );
            border-color: rgba(0,255,214,0.24);
            box-shadow: 0 12px 28px rgba(0,255,214,0.08);
            position: relative;
        }
        .psi-active:after{
            content:"";
            position:absolute;
            left: 0px;
            top: 10px;
            bottom: 10px;
            width: 4px;
            border-radius: 10px;
            background: linear-gradient(180deg, rgba(0,255,214,0.95), rgba(0,140,255,0.65));
            box-shadow: 0 0 18px rgba(0,255,214,0.55);
        }

        .psi-pill{
            margin-left:auto;
            font-size: 10px;
            padding: 4px 8px;
            border-radius: 999px;
            background: rgba(0,255,214,0.10);
            border: 1px solid rgba(0,255,214,0.18);
            color: rgba(255,255,255,0.82);
        }
        .psi-pill-ready{
            background: rgba(0,140,255,0.12);
            border: 1px solid rgba(0,140,255,0.20);
        }

        /* ===== Footer ===== */
        .psi-footer{
            margin-top: 14px;
            padding: 12px 12px;
            border-radius: 16px;
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.08);
            color: rgba(255,255,255,0.62);
            font-size: 11px;
        }
        .psi-footer b{ color: rgba(255,255,255,0.86); }

        /* ===== Cards / Hero (dipakai Home/Methodology) ===== */
        .psi-card {
            border-radius: 18px;
            padding: 16px 16px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.09);
            backdrop-filter: blur(10px);
        }
        .psi-hero {
            border-radius: 22px;
            padding: 18px 18px;
            background:
                radial-gradient(900px circle at 25% 15%, rgba(0,255,214,0.18), transparent 45%),
                radial-gradient(900px circle at 75% 30%, rgba(0,140,255,0.14), transparent 50%),
                rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.10);
            backdrop-filter: blur(10px);
        }
        .psi-kicker {
            display:inline-block;
            padding: 6px 10px;
            border-radius: 999px;
            background: rgba(0,255,214,0.12);
            border: 1px solid rgba(0,255,214,0.18);
            font-size: 12px;
            color: rgba(255,255,255,0.86);
        }
        .psi-muted { color: rgba(255,255,255,0.62); }

        div.stButton > button {
            border-radius: 14px !important;
            padding: 10px 14px !important;
            border: 1px solid rgba(255,255,255,0.16) !important;
        }

        /* ==========================================================
           ✅ SIDEBAR RADIO MENU RAPET (PILL) - seperti screenshot kamu
           - bullet radio di-hide
           - jadi pill dengan ikon + label + badge Active di kanan
           ========================================================== */

        /* group rapet */
        section[data-testid="stSidebar"] div[role="radiogroup"]{
            display:flex;
            flex-direction:column;
            gap: 12px;
            margin-top: 12px;
        }

        /* hide bullet radio */
        section[data-testid="stSidebar"] div[role="radiogroup"] input[type="radio"]{
            display:none !important;
        }

        /* label jadi pill */
        section[data-testid="stSidebar"] div[role="radiogroup"] label{
            margin:0 !important;
            padding: 12px 14px !important;
            border-radius: 18px !important;
            background: rgba(255,255,255,0.045) !important;
            border: 1px solid rgba(255,255,255,0.10) !important;
            transition: 0.18s ease;
            position: relative;
            overflow: hidden;
        }

        /* hover */
        section[data-testid="stSidebar"] div[role="radiogroup"] label:hover{
            transform: translateY(-1px);
            background: rgba(255,255,255,0.065) !important;
            border-color: rgba(255,255,255,0.14) !important;
        }

        /* label text */
        section[data-testid="stSidebar"] div[role="radiogroup"] label span{
            font-weight: 650 !important;
            color: rgba(255,255,255,0.88) !important;
            letter-spacing: 0.2px;
        }

        /* selected pill */
        section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"]{
            background: linear-gradient(90deg,
                rgba(0,255,214,0.20),
                rgba(0,140,255,0.10),
                rgba(255,255,255,0.05)
            ) !important;
            border-color: rgba(0,255,214,0.24) !important;
            box-shadow: 0 12px 28px rgba(0,255,214,0.08);
        }

        /* garis aktif kiri */
        section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"]::before{
            content:"";
            position:absolute;
            left: 0px;
            top: 10px;
            bottom: 10px;
            width: 4px;
            border-radius: 10px;
            background: linear-gradient(180deg, rgba(0,255,214,0.95), rgba(0,140,255,0.65));
            box-shadow: 0 0 18px rgba(0,255,214,0.55);
        }

        /* badge Active kanan */
        section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"]::after{
            content:"Active";
            position:absolute;
            right: 14px;
            top: 50%;
            transform: translateY(-50%);
            font-size: 10px;
            padding: 4px 8px;
            border-radius: 999px;
            background: rgba(0,255,214,0.10);
            border: 1px solid rgba(0,255,214,0.18);
            color: rgba(255,255,255,0.82);
        }

        </style>
        """,
        unsafe_allow_html=True
    )
