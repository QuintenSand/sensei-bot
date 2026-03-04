# Sensei bot
import streamlit as st


st.set_page_config(
    page_title="Sensei-bot", page_icon="⛩️", layout="wide"
)

# ---- Page Setup ----
main_page = st.Page(
    page="pages/1_bot.py",
    title="Bot",
    icon=":material/robot:",
    default=True
)
info_page = st.Page(
    page="pages/2_info.py",
    title="General",
    icon=":material/info:"
)
contact_page = st.Page(
    page="pages/3_contact.py",
    title="Contact",
    icon=":material/mail:"
)
# ---- Sidebar ----


# ---- Navigation Setup ----
pg = st.navigation(
    pages={"Pages": [main_page, info_page, contact_page]}
)
# --- Run navigation
pg.run()
