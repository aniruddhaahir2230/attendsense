import streamlit as st

from src.ui.assets import asset_data_uri


def footer_home():
    logo_url = asset_data_uri("logo.png")

    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
        <p style="font-weight:bold; color:white; margin:0;"> AttendSense - AI Attendance </p>
        <img src='{logo_url}' style='height:25px; border-radius:6px;' />
        </div>

                """, unsafe_allow_html=True)


def footer_dashboard():
    logo_url = asset_data_uri("logo.png")

    st.markdown(f"""
        <div style="margin-top:2rem; display:flex; gap:6px; justify-content:center; align-items:center">
        <p style="font-weight:bold; color:black; margin:0;"> AttendSense - AI Attendance </p>
        <img src='{logo_url}' style='height:25px; border-radius:6px;' />
        </div>

                """, unsafe_allow_html=True)
