import streamlit as st
from dotenv import load_dotenv
from supabase import create_client
import os
from datetime import datetime
import pandas as pd

#load variables
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url,key)

#set page name and icon
st.set_page_config(
    page_title="Pool Levels",
    layout="wide",
    initial_sidebar_state="collapsed",
)

#DSU logo
st.logo('assets/swim-dive-logo.jpg', size="large")

#set styles
with open("styles/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

error_message = st.empty()

col_left, col_right = st.columns([3, 2])
#create form for submission of pool levels
    
with col_left:
    st.markdown("<h1>Please enter the pool's levels:</h1>", unsafe_allow_html=True)
    with st.form("Pool Levels", clear_on_submit=False):
        
        name = st.text_input("Enter your name:")
        ph = st.number_input("Enter the pool's current pH level:", min_value=0.0, step=0.1)
        chlorine_ppm = st.number_input("Enter the pool's current chlorine level (ppm):", min_value=0.0, step=0.1)
        alkalinity = st.number_input("Enter the pool's current alkalinity level (ppm):", min_value=0.0, step=0.1)
        temperature = st.number_input("Enter the pool's current temperature (°C):", min_value=0.0, step=0.1)
        notes = st.text_area("Additional notes or observations:")
        date = datetime.now()
        submitted = st.form_submit_button("Submit")

    #if the submission works add it to the database
    if submitted:
        if not name:
            error_message.error("Please enter your name before submitting.")
        else:
            
            data = {
                "Ph": ph,
                "Chlorine PPM": chlorine_ppm,
                "Alkalinity": alkalinity,
                "Temperature": temperature,
                "notes": notes,
                "Entered": date.isoformat(),
                "Entered_By": name,
            }

            response = supabase.table("pool_levels").insert(data).execute() #insert data into the pool_levels table
            if response.data:
                st.success("Pool levels submitted successfully!")
            else:
                st.error("Failed to submit pool levels. Please try again.", use_response=True)


with col_right: 
    st.markdown("<h1>Current Pool Levels:</h1>", unsafe_allow_html=True)

    table = supabase.table("pool_levels").select("*").execute() #select all data from the pool_levels table
    if table.data:
        df = pd.DataFrame(table.data)
        df = df.sort_values(by="Entered", ascending=False) #sort the data by the date entered, with the most recent entry first
    else:
        st.error("Failed to retrieve pool levels. Please try again.")
    
    if df is not None:
        st.markdown(f"<h2>Last Update: {df['Entered'].iloc[0]}<br>By: {df['Entered_By'].iloc[0]}</h2>", unsafe_allow_html=True)

        current_ph = df['Ph'].iloc[0]
        current_chlorine = df['Chlorine PPM'].iloc[0]
        current_alkalinity = df['Alkalinity'].iloc[0]
        current_temp = df['Temperature'].iloc[0]


        #make sure it doesnt break if there is only one entry
        if len(df) >1:
            delta_ph = float(df['Ph'].iloc[0] - df['Ph'].iloc[1])
            delta_chlorine = float(df['Chlorine PPM'].iloc[0] - df['Chlorine PPM'].iloc[1])
            delta_alka = float(df['Alkalinity'].iloc[0] - df['Alkalinity'].iloc[1])
            delta_temp = float(df['Temperature'].iloc[0] - df['Temperature'].iloc[1])
        else:
            delta_ph=None
        
        #display ph metric
        st.metric(label="pH Level", value=current_ph, delta=delta_ph)
        st.metric(label="Chlorine Level", value=current_chlorine, delta=delta_chlorine)
        st.metric(label="Alkalinity Level", value=current_alkalinity,delta=delta_alka)
        st.metric(label="Temperature",value=current_temp,delta=delta_temp)
    else:
        st.error("Failed to retrieve pool levels. Please try again.")
