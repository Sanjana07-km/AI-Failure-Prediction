<<<<<<< HEAD
<<<<<<< HEAD
# ==========================================================
# AI FAILURE PREDICTION & TROUBLESHOOTING ASSISTANT
# Developed by: Sanjana Krishnaswamy
# ==========================================================

# -------------------------
# IMPORT LIBRARIES
# -------------------------

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.prediction import predict_failure
from src.rag import retrieve_documents
from src.llm import ask_llm


# -------------------------
# PAGE CONFIGURATION
# -------------------------

st.set_page_config(
    page_title="AI Failure Prediction Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -------------------------
# CUSTOM CSS
# -------------------------

st.markdown("""
<style>

.main-title{
    font-size:40px;
    font-weight:bold;
    color:#1f77b4;
}

.sub-title{
    font-size:18px;
    color:gray;
}

.metric-card{
    background-color:#f5f5f5;
    padding:15px;
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)


# -------------------------
# TITLE
# -------------------------

st.markdown(
    '<p class="main-title">🤖 AI Failure Prediction & Troubleshooting Assistant</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">'
    'Predict industrial machine failures using Machine Learning and receive AI-powered troubleshooting recommendations using RAG + LLM.'
    '</p>',
    unsafe_allow_html=True
)

st.markdown("---")


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.image(
        "https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png",
        width=180
    )

    st.title("📌 Project Information")

    st.success("Developed by")

    st.write("**Sanjana Krishnaswamy**")

    st.markdown("---")

    st.subheader("🛠 Technologies Used")

    st.write("✅ Python")

    st.write("✅ Random Forest")

    st.write("✅ Scikit-Learn")

    st.write("✅ Streamlit")

    st.write("✅ FAISS")

    st.write("✅ Sentence Transformers")

    st.write("✅ Ollama")

    st.write("✅ Phi-3 Mini")

    st.write("✅ Retrieval-Augmented Generation")

    st.markdown("---")

    st.subheader("📖 About")

    st.info(
        """
This project predicts industrial machine failures using a
Random Forest Machine Learning model.

The prediction is enhanced using Retrieval-Augmented Generation (RAG)
and a local Large Language Model (Phi-3 Mini) to provide
maintenance recommendations.
"""
    )

    st.markdown("---")

    st.caption("Version 1.0")


# ==========================================================
# USER INPUT SECTION
# ==========================================================

st.header("📝 Enter Machine Parameters")

left_col, right_col = st.columns(2)


# -------------------------
# LEFT COLUMN
# -------------------------

with left_col:

    machine_type = st.selectbox(
        "Machine Type",
        ["L", "M", "H"]
    )

    air_temp = st.number_input(
        "Air Temperature (K)",
        min_value=250.0,
        max_value=400.0,
        value=300.0,
        step=0.1
    )

    process_temp = st.number_input(
        "Process Temperature (K)",
        min_value=250.0,
        max_value=450.0,
        value=310.0,
        step=0.1
    )


# -------------------------
# RIGHT COLUMN
# -------------------------

with right_col:

    rpm = st.number_input(
        "Rotational Speed (RPM)",
        min_value=100,
        max_value=3000,
        value=1500,
        step=10
    )

    torque = st.number_input(
        "Torque (Nm)",
        min_value=0.0,
        max_value=100.0,
        value=40.0,
        step=0.5
    )

    tool_wear = st.number_input(
        "Tool Wear (minutes)",
        min_value=0,
        max_value=300,
        value=100,
        step=1
    )


st.markdown("---")


# ==========================================================
# ENCODE MACHINE TYPE
# ==========================================================

type_mapping = {

    "L": 0,

    "M": 1,

    "H": 2

}


machine = {

    "Type": type_mapping[machine_type],

    "Air temperature [K]": air_temp,

    "Process temperature [K]": process_temp,

    "Rotational speed [rpm]": rpm,

    "Torque [Nm]": torque,

    "Tool wear [min]": tool_wear

}


# ==========================================================
# ANALYZE BUTTON
# ==========================================================

analyze = st.button(
    "🚀 Analyze Machine",
    use_container_width=True
)
# ==========================================================
# MACHINE FAILURE PREDICTION
# ==========================================================

if analyze:

    # ----------------------------------------
    # Predict using Random Forest
    # ----------------------------------------

    prediction, probability = predict_failure(machine)

    st.markdown("---")

    st.header("📊 Prediction Dashboard")

    # ----------------------------------------
    # Status Message
    # ----------------------------------------

    if prediction == 1:

        st.error("🔴 Machine Failure Predicted")

    else:

        st.success("🟢 Machine Operating Normally")


    # ----------------------------------------
    # Failure Probability
    # ----------------------------------------

    st.subheader("Failure Probability")

    st.progress(float(probability))

    st.metric(
        "Failure Probability",
        f"{probability*100:.2f}%"
    )


    # ----------------------------------------
    # Risk Level
    # ----------------------------------------

    if probability < 0.30:

        risk = "🟢 LOW"

        st.success("Risk Level : LOW")

    elif probability < 0.70:

        risk = "🟠 MEDIUM"

        st.warning("Risk Level : MEDIUM")

    else:

        risk = "🔴 HIGH"

        st.error("Risk Level : HIGH")


    st.markdown("---")


    # =====================================================
    # MACHINE PARAMETERS
    # =====================================================

    st.subheader("📈 Machine Parameters")

    chart_data = pd.DataFrame({

        "Parameter":[

            "Air Temp",

            "Process Temp",

            "RPM",

            "Torque",

            "Tool Wear"

        ],

        "Value":[

            air_temp,

            process_temp,

            rpm,

            torque,

            tool_wear

        ]

    })


    fig, ax = plt.subplots(figsize=(8,4))

    ax.bar(

        chart_data["Parameter"],

        chart_data["Value"]

    )

    ax.set_ylabel("Value")

    ax.set_title("Current Machine Parameters")

    st.pyplot(fig)


    st.markdown("---")


    # =====================================================
    # MACHINE SUMMARY
    # =====================================================

    st.subheader("📋 Machine Summary")


    col1, col2, col3 = st.columns(3)

    col1.metric(

        "Machine Type",

        machine_type

    )

    col2.metric(

        "Prediction",

        "Failure" if prediction else "Normal"

    )

    col3.metric(

        "Risk",

        risk

    )


    st.markdown("---")


    # =====================================================
    # PREPARE QUERY FOR RAG
    # =====================================================

    summary = f"""

Machine Type : {machine_type}

Air Temperature : {air_temp}

Process Temperature : {process_temp}

Rotational Speed : {rpm}

Torque : {torque}

Tool Wear : {tool_wear}

Prediction : {"Failure" if prediction else "Normal"}

Failure Probability : {probability*100:.2f}%

"""
    # =====================================================
    # RETRIEVE KNOWLEDGE BASE DOCUMENTS
    # =====================================================

    docs = retrieve_documents(summary)

    context = "\n\n".join(docs)


    # =====================================================
    # SHOW RETRIEVED DOCUMENTS
    # =====================================================

    with st.expander("📚 Retrieved Knowledge Base Documents"):

        if len(docs) == 0:

            st.warning("No relevant documents found.")

        else:

            for i, doc in enumerate(docs, start=1):

                st.markdown(f"### Document {i}")

                st.write(doc)

                st.markdown("---")


    # =====================================================
    # AI RECOMMENDATION
    # =====================================================

    st.header("🤖 AI Maintenance Recommendation")

    with st.spinner("Consulting AI Assistant..."):

        response = ask_llm(summary, context)

    st.success("Recommendation Generated Successfully")

    st.markdown(response)


    # =====================================================
    # DOWNLOAD REPORT
    # =====================================================

    report = f"""
====================================================
AI FAILURE PREDICTION REPORT
====================================================

Machine Type:
{machine_type}

Air Temperature:
{air_temp} K

Process Temperature:
{process_temp} K

Rotational Speed:
{rpm} RPM

Torque:
{torque} Nm

Tool Wear:
{tool_wear} minutes

----------------------------------------------------

Prediction:

{"Machine Failure" if prediction else "Machine Operating Normally"}

Failure Probability:

{probability*100:.2f} %

Risk Level:

{risk}

----------------------------------------------------

AI Recommendation

{response}

====================================================
Generated using

Random Forest
FAISS
Sentence Transformers
Ollama
Phi-3 Mini
Streamlit

====================================================
"""

    st.download_button(

        label="📥 Download AI Report",

        data=report,

        file_name="AI_Failure_Report.txt",

        mime="text/plain"

    )


    # =====================================================
    # FOOTER
    # =====================================================

    st.markdown("---")

    st.caption(
        "Developed by Sanjana Krishnaswamy | "
        "AI Failure Prediction & Troubleshooting Assistant"
=======
=======

>>>>>>> a3471b5 (Save SQL project and application updates)
# ==========================================================
# AI FAILURE PREDICTION & TROUBLESHOOTING ASSISTANT
# Developed by: Sanjana Krishnaswamy
# ==========================================================

# -------------------------
# IMPORT LIBRARIES
# -------------------------

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.prediction import predict_failure
from src.rag import retrieve_documents
from src.llm import ask_llm

# SQL DATABASE INTEGRATION
from sql_analytics import (
    get_failure_summary,
    get_machine_type_analysis,
    get_high_wear_machines
)


# -------------------------
# PAGE CONFIGURATION
# -------------------------

st.set_page_config(
    page_title="AI Failure Prediction Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -------------------------
# CUSTOM CSS
# -------------------------

st.markdown("""
<style>

.main-title {
    font-size: 40px;
    font-weight: bold;
    color: #1f77b4;
}

.sub-title {
    font-size: 18px;
    color: gray;
}

.metric-card {
    background-color: #f5f5f5;
    padding: 15px;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# TITLE
# ==========================================================

st.markdown(
    '<p class="main-title">🤖 AI Failure Prediction & Troubleshooting Assistant</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">'
    'Predict industrial machine failures using Machine Learning '
    'and receive AI-powered troubleshooting recommendations using RAG + LLM.'
    '</p>',
    unsafe_allow_html=True
)

st.markdown("---")


# ==========================================================
# SQL ANALYTICS DASHBOARD
# ==========================================================

st.header("📊 Historical Machine Failure Analytics")

st.caption("Live analytics retrieved from MySQL database")

try:

    summary_df = get_failure_summary()
    type_df = get_machine_type_analysis()
    wear_df = get_high_wear_machines()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Machines",
        f"{int(summary_df.iloc[0]['total_machines']):,}"
    )

    col2.metric(
        "Failed Machines",
        f"{int(summary_df.iloc[0]['failed_machines']):,}"
    )

    col3.metric(
        "Failure Rate",
        f"{summary_df.iloc[0]['failure_rate']:.2f}%"
    )

    st.subheader("Failure Rate by Machine Type")

    st.bar_chart(
        type_df.set_index("machine_type")["failure_rate"]
    )

    st.subheader("High Tool-Wear Machines")

    st.dataframe(
        wear_df,
        use_container_width=True
    )

except Exception as error:

    st.warning(f"SQL analytics unavailable: {error}")

st.markdown("---")


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.image(
        "https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png",
        width=180
    )

    st.title("📌 Project Information")

    st.success("Developed by")

    st.write("**Sanjana Krishnaswamy**")

    st.markdown("---")

    st.subheader("🛠 Technologies Used")

    st.write("✅ Python")
    st.write("✅ Random Forest")
    st.write("✅ Scikit-Learn")
    st.write("✅ Streamlit")
    st.write("✅ FAISS")
    st.write("✅ Sentence Transformers")
    st.write("✅ Ollama")
    st.write("✅ Phi-3 Mini")
    st.write("✅ Retrieval-Augmented Generation")
    st.write("✅ MySQL")
    st.write("✅ SQLAlchemy")
    st.write("✅ PyMySQL")

    st.markdown("---")

    st.subheader("📖 About")

    st.info("""
    This project predicts industrial machine failures using a
    Random Forest Machine Learning model.

    The prediction is enhanced using Retrieval-Augmented Generation (RAG)
    and a local Large Language Model (Phi-3 Mini) to provide
    maintenance recommendations.

    MySQL integration provides historical machine failure analytics
    and maintenance insights.
    """)

    st.markdown("---")

    st.caption("Version 2.0")


# ==========================================================
# USER INPUT SECTION
# ==========================================================

st.header("📝 Enter Machine Parameters")

left_col, right_col = st.columns(2)


# -------------------------
# LEFT COLUMN
# -------------------------

with left_col:

    machine_type = st.selectbox(
        "Machine Type",
        ["L", "M", "H"]
    )

    air_temp = st.number_input(
        "Air Temperature (K)",
        min_value=250.0,
        max_value=400.0,
        value=300.0,
        step=0.1
    )

    process_temp = st.number_input(
        "Process Temperature (K)",
        min_value=250.0,
        max_value=450.0,
        value=310.0,
        step=0.1
    )


# -------------------------
# RIGHT COLUMN
# -------------------------

with right_col:

    rpm = st.number_input(
        "Rotational Speed (RPM)",
        min_value=100,
        max_value=3000,
        value=1500,
        step=10
    )

    torque = st.number_input(
        "Torque (Nm)",
        min_value=0.0,
        max_value=100.0,
        value=40.0,
        step=0.5
    )

    tool_wear = st.number_input(
        "Tool Wear (minutes)",
        min_value=0,
        max_value=300,
        value=100,
        step=1
    )


st.markdown("---")


# ==========================================================
# ENCODE MACHINE TYPE
# ==========================================================

type_mapping = {
    "L": 0,
    "M": 1,
    "H": 2
}

machine = {
    "Type": type_mapping[machine_type],
    "Air temperature [K]": air_temp,
    "Process temperature [K]": process_temp,
    "Rotational speed [rpm]": rpm,
    "Torque [Nm]": torque,
    "Tool wear [min]": tool_wear
}


# ==========================================================
# ANALYZE BUTTON
# ==========================================================

analyze = st.button(
    "🚀 Analyze Machine",
    use_container_width=True
)


# ==========================================================
# MACHINE FAILURE PREDICTION
# ==========================================================

if analyze:

    # ----------------------------------------
    # Predict using Random Forest
    # ----------------------------------------

    prediction, probability = predict_failure(machine)

    st.markdown("---")

    st.header("📊 Prediction Dashboard")

    # ----------------------------------------
    # Status Message
    # ----------------------------------------

    if prediction == 1:

        st.error("🔴 Machine Failure Predicted")

    else:

        st.success("🟢 Machine Operating Normally")

    # ----------------------------------------
    # Failure Probability
    # ----------------------------------------

    st.subheader("Failure Probability")

    st.progress(float(probability))

    st.metric(
        "Failure Probability",
        f"{probability * 100:.2f}%"
    )

    # ----------------------------------------
    # Risk Level
    # ----------------------------------------

    if probability < 0.30:

        risk = "🟢 LOW"

        st.success("Risk Level : LOW")

    elif probability < 0.70:

        risk = "🟠 MEDIUM"

        st.warning("Risk Level : MEDIUM")

    else:

        risk = "🔴 HIGH"

        st.error("Risk Level : HIGH")

    st.markdown("---")

    # =====================================================
    # MACHINE PARAMETERS
    # =====================================================

    st.subheader("📈 Machine Parameters")

    chart_data = pd.DataFrame({
        "Parameter": [
            "Air Temp",
            "Process Temp",
            "RPM",
            "Torque",
            "Tool Wear"
        ],
        "Value": [
            air_temp,
            process_temp,
            rpm,
            torque,
            tool_wear
        ]
    })

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(
        chart_data["Parameter"],
        chart_data["Value"]
    )

    ax.set_ylabel("Value")
    ax.set_title("Current Machine Parameters")

    st.pyplot(fig)

    st.markdown("---")

    # =====================================================
    # MACHINE SUMMARY
    # =====================================================

    st.subheader("📋 Machine Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Machine Type",
        machine_type
    )

    col2.metric(
        "Prediction",
        "Failure" if prediction else "Normal"
    )

    col3.metric(
        "Risk",
        risk
    )

    st.markdown("---")

    # =====================================================
    # PREPARE QUERY FOR RAG
    # =====================================================

    summary = f"""
    Machine Type : {machine_type}

    Air Temperature : {air_temp}

    Process Temperature : {process_temp}

    Rotational Speed : {rpm}

    Torque : {torque}

    Tool Wear : {tool_wear}

    Prediction : {"Failure" if prediction else "Normal"}

    Failure Probability : {probability * 100:.2f}%
    """

    # =====================================================
    # RETRIEVE KNOWLEDGE BASE DOCUMENTS
    # =====================================================

    docs = retrieve_documents(summary)

    context = "\n\n".join(docs)

    # =====================================================
    # SHOW RETRIEVED DOCUMENTS
    # =====================================================

    with st.expander("📚 Retrieved Knowledge Base Documents"):

        if len(docs) == 0:

            st.warning("No relevant documents found.")

        else:

            for i, doc in enumerate(docs, start=1):

                st.markdown(f"### Document {i}")

                st.write(doc)

                st.markdown("---")

    # =====================================================
    # AI RECOMMENDATION
    # =====================================================

    st.header("🤖 AI Maintenance Recommendation")

    with st.spinner("Consulting AI Assistant..."):

        response = ask_llm(summary, context)

    st.success("Recommendation Generated Successfully")

    st.markdown(response)

    # =====================================================
    # DOWNLOAD REPORT
    # =====================================================

    report = f"""
====================================================
AI FAILURE PREDICTION REPORT
====================================================

Machine Type:
{machine_type}

Air Temperature:
{air_temp} K

Process Temperature:
{process_temp} K

Rotational Speed:
{rpm} RPM

Torque:
{torque} Nm

Tool Wear:
{tool_wear} minutes

----------------------------------------------------

Prediction:

{"Machine Failure" if prediction else "Machine Operating Normally"}

Failure Probability:

{probability * 100:.2f} %

Risk Level:

{risk}

----------------------------------------------------

AI Recommendation

{response}

====================================================
Generated using

Random Forest
FAISS
Sentence Transformers
Ollama
Phi-3 Mini
Streamlit
MySQL
SQLAlchemy

====================================================
"""

    st.download_button(
        label="📥 Download AI Report",
        data=report,
        file_name="AI_Failure_Report.txt",
        mime="text/plain"
    )

    # =====================================================
    # FOOTER
    # =====================================================

    st.markdown("---")

    st.caption(
        "Developed by Sanjana Krishnaswamy | "
        "AI Failure Prediction & Troubleshooting Assistant"
<<<<<<< HEAD
>>>>>>> 6ad776d (Initial commit - AI Failure Prediction & Troubleshooting Assistant)
    )
=======
    )
>>>>>>> a3471b5 (Save SQL project and application updates)
