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

        /* ==========================================================
           ✅ HIDE STREAMLIT DEFAULT MULTIPAGE NAV (folder pages/)
           (biar sidebar gak double)
           ========================================================== */
        section[data-testid="stSidebar"] [data-testid="stSidebarNav"],
        section[data-testid="stSidebar"] [data-testid="stSidebarNavItems"],
        section[data-testid="stSidebar"] [data-testid="stSidebarNavSeparator"]{
            display:none !important;
        }

        /* ===== Sidebar ===== */
        section[data-testid="stSidebar"]{
            background: linear-gradient(180deg, rgba(10, 14, 26, 0.94) 0%, rgba(6, 10, 20, 0.94) 100%);
            border-right: 1px solid rgba(255,255,255,0.08);
        }
        section[data-testid="stSidebar"] .stSidebarContent{
            padding: 14px 12px 12px 12px;
        }

        /* ===== Top badge ===== */
        .psi-badge{
            display:flex; gap:10px; align-items:center;
            padding: 12px 12px;
            border-radius: 18px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.10);
            backdrop-filter: blur(10px);
            margin-bottom: 12px;
            position: relative;
            overflow: hidden;
        }
        .psi-badge:before{
            content:"";
            position:absolute; inset:-2px;
            background: radial-gradient(500px circle at 15% 25%, rgba(0,255,214,0.18), transparent 55%),
                        radial-gradient(500px circle at 85% 35%, rgba(0,140,255,0.14), transparent 55%);
            opacity: 0.9;
            pointer-events:none; /* penting: jangan nutup klik */
        }
        .psi-dot{
            width:10px; height:10px; border-radius:999px;
            background:#00FFD6;
            box-shadow:0 0 16px rgba(0,255,214,0.70);
            flex:0 0 auto;
            position:relative; z-index:2;
        }
        .psi-title{ font-weight:800; font-size:14px; color:rgba(255,255,255,0.92); position:relative; z-index:2; }
        .psi-subtitle{ margin-top:2px; font-size:11px; color:rgba(255,255,255,0.60); position:relative; z-index:2; }

        /* ===== Footer ===== */
        .psi-footer{
            margin-top: 12px;
            padding: 10px 10px;
            border-radius: 16px;
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.08);
            color: rgba(255,255,255,0.62);
            font-size: 11px;
        }
        .psi-footer b{ color: rgba(255,255,255,0.86); }

        /* ===== Cards / Hero ===== */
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

        /* ==========================================================
           ✅ SIDEBAR RADIO -> PILL (stabil)
           ========================================================== */

        /* container radiogroup */
        section[data-testid="stSidebar"] div[role="radiogroup"]{
            display:flex;
            flex-direction:column;
            gap: 10px;
            margin-top: 8px;
        }

        /* label jadi pill */
        section[data-testid="stSidebar"] div[role="radiogroup"] label{
            margin:0 !important;
            padding: 10px 12px !important;
            border-radius: 16px !important;
            background: rgba(255,255,255,0.045) !important;
            border: 1px solid rgba(255,255,255,0.10) !important;
            transition: 0.18s ease;
            position: relative;
            overflow: hidden;
            cursor: pointer;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label:hover{
            transform: translateY(-1px);
            background: rgba(255,255,255,0.065) !important;
            border-color: rgba(255,255,255,0.14) !important;
        }

        /* teks */
        section[data-testid="stSidebar"] div[role="radiogroup"] label span{
            font-weight: 650 !important;
            color: rgba(255,255,255,0.88) !important;
        }

        /* ✅ hide "radio circle" tapi jangan matikan inputnya */
        section[data-testid="stSidebar"] div[role="radiogroup"] input{
            opacity: 0 !important;
            position: absolute !important;
            left: -9999px !important;
        }

        /* ===== ACTIVE STATE ===== */
        section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"]{
            background: linear-gradient(90deg,
                rgba(0,255,214,0.22),
                rgba(0,140,255,0.12),
                rgba(255,255,255,0.05)
            ) !important;
            border-color: rgba(0,255,214,0.26) !important;
            box-shadow: 0 14px 30px rgba(0,255,214,0.10);
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"]::before{
            content:"";
            position:absolute;
            left: 0px;
            top: 9px;
            bottom: 9px;
            width: 4px;
            border-radius: 10px;
            background: linear-gradient(180deg, rgba(0,255,214,0.95), rgba(0,140,255,0.65));
            box-shadow: 0 0 18px rgba(0,255,214,0.55);
            pointer-events:none;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"]::after{
            content:"Active";
            position:absolute;
            right: 12px;
            top: 50%;
            transform: translateY(-50%);
            font-size: 10px;
            padding: 4px 8px;
            border-radius: 999px;
            background: rgba(0,255,214,0.10);
            border: 1px solid rgba(0,255,214,0.18);
            color: rgba(255,255,255,0.86);
            pointer-events:none;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
