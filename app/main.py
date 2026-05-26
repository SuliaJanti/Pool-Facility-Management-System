


import streamlit as st
from dotenv import load_dotenv
from supabase import create_client
import os
from datetime import datetime

#load variables
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url,key)

#set page name and icon
st.set_page_config(
    page_title="Pool Facility Management System",
    layout="centered",
    page_icon="🏊‍♂️",
    initial_sidebar_state="collapsed",
)

#DSU logo
st.logo('assets/swim-dive-logo.jpg', size="large")

#set styles
with open("styles/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

#page
st.markdown("<h1>Welcome to the <br>Pool Facility Management System</h1>", unsafe_allow_html=True)


#page links
st.page_link("pages/Pool_Levels.py", label="Pool Levels")
