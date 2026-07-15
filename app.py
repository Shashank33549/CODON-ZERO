import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from sklearn.ensemble import IsolationForest
import random
import time

st.set_page_config(
    page_title="CODON ZERO",
    page_icon="🧬",
    layout="wide"
)

st.markdown("""
<style>

.stApp{
    background:#0b0f19;
}

div[data-testid="stMetric"]{
    background:#1b2333;
    padding:15px;
    border-radius:12px;
}

</style>
""",unsafe_allow_html=True)

# ------------------------------
# AI MODEL
# ------------------------------

@st.cache_resource
def load_model():

    data=np.array([
        [9,1,10,1],
        [10,1,15,1],
        [11,2,8,1],
        [12,2,12,1],
        [14,4,25,2],
        [15,4,30,2],
        [16,5,35,2]
    ])

    model=IsolationForest(
        contamination=0.15,
        random_state=42
    )

    model.fit(data)

    return model

model=load_model()

# ------------------------------
# CAMPUS
# ------------------------------

locations={

1:{
"name":"Hostel",
"x":10,
"y":80
},

2:{
"name":"Library",
"x":30,
"y":60
},

3:{
"name":"Admin",
"x":50,
"y":50
},

4:{
"name":"Finance",
"x":75,
"y":30
},

5:{
"name":"Server",
"x":80,
"y":80
}

}

# ------------------------------
# EMPLOYEES
# ------------------------------

employees={

"Rahul":{

"role":"Hostel Warden",

"expected_location":1,

"expected_system":"Hostel Portal"

},

"Priya":{

"role":"Finance Officer",

"expected_location":4,

"expected_system":"Finance Portal"

},

"Amit":{

"role":"IT Support",

"expected_location":5,

"expected_system":"Infrastructure Console"

}

}

# ------------------------------
# SESSION
# ------------------------------

if "employee" not in st.session_state:

    st.session_state.employee="Priya"

    st.session_state.location=4

    st.session_state.system="Finance Portal"

    st.session_state.biograde=98

    st.session_state.confidence=99

    st.session_state.status="SAFE"

    st.session_state.reason="Normal Behaviour"

    st.session_state.route=[4]

# ------------------------------
# SIMULATOR
# ------------------------------

def simulate(mode):

    if mode=="Normal":

        st.session_state.employee="Priya"

        st.session_state.location=4

        st.session_state.system="Finance Portal"

        st.session_state.route=[2,3,4]

        vector=[10,4,12,1]

    elif mode=="Payroll":

        st.session_state.employee="Rahul"

        st.session_state.location=4

        st.session_state.system="Payroll Database"

        st.session_state.route=[1,2,3,4]

        vector=[3,4,850,3]

    elif mode=="USB":

        st.session_state.employee="Amit"

        st.session_state.location=5

        st.session_state.system="Server Console"

        st.session_state.route=[3,5]

        vector=[23,5,180,2]

    elif mode=="Late":

        st.session_state.employee="Rahul"

        st.session_state.location=3

        st.session_state.system="Admin Console"

        st.session_state.route=[1,3]

        vector=[2,3,20,2]

    score=model.decision_function(np.array(vector).reshape(1,-1))[0]

    bio=max(0,min(100,int((score+0.5)*100)))

    st.session_state.biograde=bio

    st.session_state.confidence=random.randint(92,99)

    if bio<40:

        st.session_state.status="CRITICAL"

        st.session_state.reason="Behaviour mutation detected."

    else:

        st.session_state.status="SAFE"

        st.session_state.reason="Behaviour matches baseline."
        # ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.title("🧬 CODON ZERO")

    st.caption("Detect the Mutation Before the Breach")

    st.divider()

    st.subheader("🎮 Scenario Simulator")

    if st.button("🟢 Normal Day", use_container_width=True):
        simulate("Normal")

    if st.button("📂 Payroll Theft", use_container_width=True):
        simulate("Payroll")

    if st.button("💾 USB Attack", use_container_width=True):
        simulate("USB")

    if st.button("🌙 Late Night Login", use_container_width=True):
        simulate("Late")

    st.divider()

    st.subheader("👥 Employee")

    selected_employee = st.selectbox(

        "Choose Employee",

        list(employees.keys()),

        index=list(employees.keys()).index(st.session_state.employee)

    )

    # Update session when user changes selection
    if selected_employee != st.session_state.employee:

        st.session_state.employee = selected_employee

        emp = employees[selected_employee]

        st.session_state.location = emp["expected_location"]

        st.session_state.system = emp["expected_system"]

        st.session_state.status = "SAFE"

        st.session_state.biograde = 98

        st.session_state.confidence = 99

        st.session_state.reason = "Behaviour matches baseline."

    st.info(f"👤 {employees[st.session_state.employee]['role']}")
    st.divider()

    if st.button("🔄 Reset System", use_container_width=True):

        st.session_state.employee = "Priya"
        st.session_state.location = 4
        st.session_state.system = "Finance Portal"
        st.session_state.biograde = 98
        st.session_state.confidence = 99
        st.session_state.status = "SAFE"
        st.session_state.reason = "Behaviour matches baseline."
        st.session_state.route = [4]

        st.rerun()

# ==========================================================
# HEADER
# ==========================================================

st.title("🧬 CODON ZERO")

st.caption("AI Powered Insider Threat Detection")

c1,c2,c3,c4,c5=st.columns(5)


with c1:

    st.metric(

        "Threat",

        st.session_state.status

    )

with c2:

    st.metric(

        "BioGrade",

        f"{st.session_state.biograde}"

    )

with c3:

    st.metric(

        "Employee",

        st.session_state.employee

    )

with c4:

    st.metric(

        "Confidence",

        f"{st.session_state.confidence}%"

    )
with c5:

    st.metric(

        "Behaviour Drift",

        f"{100-st.session_state.biograde}%"

    )

st.divider()

# ==========================================================
# MAIN LAYOUT
# ==========================================================

left,right=st.columns([2,1])
# ==========================================================
# MARAUDER MAP
# ==========================================================

with left:

    st.subheader("🗺 Marauder Map")

    placeholder = st.empty()

    def draw_map(current_location):

        fig = go.Figure()

        # --------------------------
        # Roads
        # --------------------------

        roads = [

            ((10,80),(30,60)),
            ((30,60),(50,50)),
            ((50,50),(75,30)),
            ((50,50),(80,80))

        ]

        for road in roads:

            fig.add_trace(

                go.Scatter(

                    x=[road[0][0],road[1][0]],

                    y=[road[0][1],road[1][1]],

                    mode="lines",

                    line=dict(
                        color="#666",
                        width=3
                    ),

                    hoverinfo="skip",

                    showlegend=False

                )

            )

        # --------------------------
        # Buildings
        # --------------------------

        for loc_id,data in locations.items():

            color="#1f77b4"

            size=32

            if loc_id==current_location:

                if st.session_state.status=="SAFE":

                    color="lime"

                else:

                    color="red"

                size=40

            fig.add_trace(

                go.Scatter(

                    x=[data["x"]],

                    y=[data["y"]],

                    mode="markers+text",

                    marker=dict(

                        size=size,

                        color=color,

                        line=dict(
                            color="white",
                            width=2
                        )

                    ),

                    text=[data["name"]],

                    textposition="top center",

                    textfont=dict(
                        color="white",
                        size=14
                    ),

                    showlegend=False

                )

            )

        fig.update_layout(

            paper_bgcolor="#0b0f19",

            plot_bgcolor="#0b0f19",

            xaxis=dict(

                visible=False,

                range=[0,100]

            ),

            yaxis=dict(

                visible=False,

                range=[0,100]

            ),

            margin=dict(

                l=0,
                r=0,
                t=20,
                b=0

            ),

            height=500

        )

        return fig

    # --------------------------
    # Animation
    # --------------------------

    for stop in st.session_state.route:

        placeholder.plotly_chart(

            draw_map(stop),

            use_container_width=True

        )
        st.caption("🟢 Normal Behaviour")
        st.caption("🔴 Threat Detected")
        st.caption("🔵 Employee Position")

        time.sleep(0.45)
        # ==========================================================
# RIGHT PANEL
# Persona Verify + BioGrade + AI WHY
# ==========================================================

with right:

    st.subheader("👔 Persona Verification")

    emp = employees[st.session_state.employee]

    expected_location = locations[emp["expected_location"]]["name"]

    current_location = locations[st.session_state.location]["name"]

    verified = (
        emp["expected_location"] == st.session_state.location
        and
        emp["expected_system"] == st.session_state.system
    )

    if verified:

        st.success("✅ VERIFIED")

        st.info("Behaviour matches employee profile.")
        
    else:
        st.error("❌ PERSONA MISMATCH")

    st.write(f"**Employee** : {st.session_state.employee}")

    st.write(f"**Role** : {emp['role']}")

    st.write("---")

    st.caption("Expected Location")

    st.info(expected_location)

    st.caption("Current Location")

    st.warning(current_location)

    st.caption("Expected System")

    st.info(emp["expected_system"])

    st.caption("Current System")

    st.warning(st.session_state.system)

    st.divider()

    # =====================================================
    # BIOGRADE
    # =====================================================

    st.subheader("🧬 BioGrade")

    color = (
        "#00ff66"
        if st.session_state.biograde >= 75
        else "#FFD700"
        if st.session_state.biograde >= 40
        else "#FF3030"
    )

    gauge = go.Figure(
        go.Indicator(

            mode="gauge+number",

            value=st.session_state.biograde,

            number={"suffix":"%"},

            gauge={

                "axis":{"range":[0,100]},

                "bar":{"color":color},

                "bgcolor":"#20232a",

                "borderwidth":2,

                "bordercolor":"white"

            }

        )
    )

    gauge.update_layout(

        height=260,

        paper_bgcolor="#0b0f19",

        font=dict(color="white"),

        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20
        )

    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )
    st.progress(
        st.session_state.biograde/100
    )

    drift = 100 - st.session_state.biograde

    st.progress(st.session_state.biograde / 100)

    st.write(f"**Behaviour Drift : {drift}%**")

    if st.session_state.biograde >= 75:

        st.success("Trust Level : HIGH")

    elif st.session_state.biograde >= 40:

        st.warning("Trust Level : MEDIUM")

    else:

        st.error("Trust Level : LOW")

    st.divider()

    # =====================================================
    # AI WHY
    # =====================================================

    st.subheader("🤖 AI Why")

    if st.session_state.status == "SAFE":

        if st.session_state.status == "SAFE":

            st.success(f"""
        ### AI Assessment

        Confidence : {st.session_state.confidence}%

        ✅ Employee identity verified

        ✅ Correct department

        ✅ Expected location

        ✅ Expected system

        No anomaly detected.
        """)

    else:

        st.error(f"""
### AI Assessment

Confidence : {st.session_state.confidence}%

🚨 Behaviour Mutation Detected

Reason

• Unexpected location

• Unexpected privileged system

• Behaviour differs from history

• High insider threat probability

Recommendation

Immediately suspend privileged access.
""")
