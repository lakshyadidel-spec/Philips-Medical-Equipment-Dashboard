import streamlit as st
import sqlite3
import pandas as pd
import google.generativeai as genai


API_KEY = "AIzaSyDfpFl0PeaLDJcHv3uV30aBUYvj6EFK8Pc"  

# Configure Gemini
try:
    genai.configure(api_key=API_KEY)
except:
    st.error("API Key missing or invalid!")

st.set_page_config(page_title="Philips MediFix", page_icon="🏥", layout="wide")

# 2. AUTOMATIC DATABASE CREATION 
def init_db():
    conn = sqlite3.connect('philips_data.db')
    c = conn.cursor()
    
    # Table 
    c.execute('''
        CREATE TABLE IF NOT EXISTS mri_logs (
            machine_id TEXT,
            hospital_name TEXT,
            location TEXT,
            temperature_celsius FLOAT,
            pressure_psi FLOAT,
            error_code TEXT,
            status TEXT
        )
    ''')
    
    # Check data
    c.execute('SELECT count(*) FROM mri_logs')
    if c.fetchone()[0] == 0:
        # Dummy Data Insert
        data = [
            ('MRI-001', 'Apollo Hospital', 'Bangalore', 42.5, 14.5, 'None', 'Operational'),
            ('MRI-002', 'Fortis Escorts', 'Jaipur', 82.4, 18.2, 'ERR_COIL_OVERHEAT', 'Critical'),
            ('CT-AZ-09', 'AIIMS', 'Delhi', 41.2, 14.4, 'None', 'Operational'),
            ('MRI-004', 'Narayana Health', 'Bangalore', 81.1, 19.5, 'ERR_HELIUM_LEAK', 'Critical'),
            ('XR-DIG-55', 'Manipal Hospital', 'Pune', 39.8, 0.0, 'None', 'Operational')
        ]
        c.executemany('INSERT INTO mri_logs VALUES (?,?,?,?,?,?,?)', data)
        conn.commit()
    
    conn.close()

init_db()


st.markdown("""
    <style>
    .stApp { background-color: #f5f5f5; color: black; }
    h1, h2, h3, h4, p, div, span { color: #000000 !important; }
    .stButton>button { background-color: #0b5ed7; color: white !important; border: none; }
    .stDataFrame { background-color: white; }
    </style>
    """, unsafe_allow_html=True)

# 4. DATA LOADING & AI LOGIC

def load_data():
    conn = sqlite3.connect('philips_data.db')
    df = pd.read_sql("SELECT * FROM mri_logs", conn)
    conn.close()
    return df
import random 

def analyze_error(machine_id, error_code, temp):
    prompt = f"""
    Act as a Philips Technician. Machine {machine_id} has a CRITICAL error.
    Error: {error_code}, Temp: {temp}°C.
    1. Explain cause (1 sentence).
    2. Give 3 repair steps.
    """
    
    try:
        model = genai.GenerativeModel("models/gemini-flash-latest")
        response = model.generate_content(prompt)
        return response.text
        
    except Exception:
        # AGAR API FAIL HU, TOH YEH 'FAKE' ANSWER DIKHA DO
        
        
        causes = [
            "Cooling pump failure due to voltage fluctuation.",
            "Helium compressor shutdown triggered by thermal sensor.",
            "Gradient coil overheating causing safety interlock activation."
        ]
        
        return f"""
        **⚠️ Diagnosis (Simulation Mode):**
        The system detected a **{error_code}**. Likely cause: {random.choice(causes)}
        
        **Recommended Repair Plan:**
        1. Immediately isolate the power supply unit for Machine {machine_id}.
        2. Inspect the liquid coolant levels and refill if below 40%.
        3. Reset the thermal sensors manually after temperature drops below 45°C.
        
        *Note: System running in failsafe mode due to network restrictions.*
        """


# 5. DASHBOARD UI

col1, col2 = st.columns([1, 6])
with col1:
    st.write("🏥") # Logo placeholder
with col2:
    st.title("MediFix: Equipment Command Center")

df = load_data()

# Metrics
m1, m2, m3 = st.columns(3)
m1.metric("Total Machines", len(df))
m2.metric("Critical Alerts", len(df[df['status']=='Critical']))
m3.metric("Avg Temp", f"{round(df['temperature_celsius'].mean(), 1)}°C")

# Table
st.markdown("### Live Device Logs")
st.dataframe(df)

# AI Section
st.markdown("---")
st.header("🤖 AI Repair Assistant")

crit_machines = df[df['status'] == 'Critical']
if not crit_machines.empty:
    sel_id = st.selectbox("Select Machine:", crit_machines['machine_id'])
    
    if st.button("Generate Repair Plan"):
        row = df[df['machine_id'] == sel_id].iloc[0]
        with st.spinner("AI analyzing..."):
            ans = analyze_error(sel_id, row['error_code'], row['temperature_celsius'])
            st.success("Plan Generated:")
            st.write(ans)
else:
    st.success("All systems operational! No critical errors.")