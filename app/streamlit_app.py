
import sys
from pathlib import Path
from datetime import datetime

import streamlit as st
import pandas as pd
import plotly.express as px

from PIL import Image

ROOT_DIR = Path(__file__).resolve().parent.parent

if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from config import MODEL_PATH, CLASS_NAMES_PATH
from database.db import (
    initialize_database,
    save_detection,
    get_all_detections,
    get_detection_count
)
from src.prediction import PlantDiseasePredictor
from src.recommendation_engine import get_recommendations
from app.dashboard_utils import (
    get_plant_image,
    format_disease_name
)

# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------

st.set_page_config(
    page_title="FloraAI | Plant Intelligence",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------
# LOAD CSS
# ------------------------------------------------

CSS_PATH = ROOT_DIR / "assets" / "style.css"

if CSS_PATH.exists():
    st.markdown(
        f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )

initialize_database()


# ------------------------------------------------
# MODEL
# ------------------------------------------------

@st.cache_resource
def load_predictor():
    if not MODEL_PATH.exists() or not CLASS_NAMES_PATH.exists():
        return None

    try:
        return PlantDiseasePredictor()
    except Exception as error:
        st.error(f"Could not load model: {error}")
        return None


predictor = load_predictor()


# ------------------------------------------------
# SESSION STATE
# ------------------------------------------------

if "active_result" not in st.session_state:
    st.session_state.active_result = None

if "active_image" not in st.session_state:
    st.session_state.active_image = None


# ------------------------------------------------
# HELPERS
# ------------------------------------------------

def header(title, subtitle):
    st.markdown(
        f"""
        <div class="page-heading">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def card_metric(title, value, icon):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <p>{title}</p>
            <h2>{value}</h2>
        </div>
        """,
        unsafe_allow_html=True
    )


def get_health_label(label):
    return "Healthy" if "healthy" in label.lower() else "Affected"


def display_recommendations(result):

    data = get_recommendations(result["disease"])

    st.markdown("### Diagnosis summary")
    st.write(data["description"])

    treatment, prevention, symptoms = st.tabs(
        ["🌿 Treatment", "🛡️ Prevention", "🔎 Symptoms"]
    )

    with treatment:
        for index, item in enumerate(data["treatment"], 1):
            st.markdown(f"**{index}.** {item}")

    with prevention:
        for index, item in enumerate(data["prevention"], 1):
            st.markdown(f"**{index}.** {item}")

    with symptoms:
        for item in data["symptoms"]:
            st.markdown(f"- {item}")


# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------

with st.sidebar:

    st.markdown(
        """
        <div class="brand-box">
            <div class="brand-logo">🌿</div>
            <div>
                <h2>FloraAI</h2>
                <p>Plant Diagnostics</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    page = st.radio(
        "WORKSPACE",
        [
            "Overview",
            "Disease Detection",
            "Disease Analysis",
            "Treatment & Prevention",
            "Historical Scan Log",
            "Analytics",
            "Settings"
        ],
        label_visibility="visible"
    )

    st.markdown("---")

    if predictor:
        st.success("AI Model Online")
    else:
        st.warning("Model Not Trained")

    st.markdown(
        """
        <div class="sidebar-bottom">
            <span>🌱 FloraAI Diagnostics</span>
            <br>
            <small>AI Plant Intelligence System</small>
        </div>
        """,
        unsafe_allow_html=True
    )


# ------------------------------------------------
# OVERVIEW
# ------------------------------------------------

if page == "Overview":

    header(
        "Plant Health Dashboard",
        "Intelligent plant disease and disorder monitoring system."
    )

    records = get_all_detections()

    total = len(records)

    healthy = sum(
        1 for row in records
        if "healthy" in row[2].lower()
    )

    affected = total - healthy

    healthy_rate = healthy / total * 100 if total else 0

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        card_metric("Total Scans", total, "📷")

    with c2:
        card_metric("Affected Results", affected, "🦠")

    with c3:
        card_metric("Healthy Results", healthy, "🌿")

    with c4:
        card_metric("Healthy Rate", f"{healthy_rate:.1f}%", "💚")

    st.markdown("### Welcome to FloraAI")

    left, right = st.columns([1.5, 1])

    with left:
        st.image(
            get_plant_image("hero"),
            use_container_width=True
        )

    with right:
        st.markdown(
            """
            <div class="welcome-card">
                <h2>Smart Plant Diagnostics</h2>
                <p>
                Analyze leaf images with deep learning and receive
                useful plant health information.
                </p>
                <ul>
                    <li>Multi-crop disease classification</li>
                    <li>Disorder identification</li>
                    <li>AI confidence estimation</li>
                    <li>Prevention information</li>
                    <li>Historical scan records</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### Recent Scan History")

    if records:
        df = pd.DataFrame(
            records,
            columns=[
                "ID", "Image", "Condition",
                "Confidence", "Date"
            ]
        )

        st.dataframe(
            df.head(5),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No plant images analyzed yet.")


# ------------------------------------------------
# DISEASE DETECTION
# ------------------------------------------------

elif page == "Disease Detection":

    header(
        "AI Crop Disease Detection",
        "Upload a plant leaf image for AI-powered disease classification."
    )

    left, right = st.columns([1.05, 1])

    with left:

        st.markdown("### Upload Plant Image")

        uploaded = st.file_uploader(
            "Choose a leaf image",
            type=["jpg", "jpeg", "png"],
            key="plant_upload"
        )

        if uploaded:

            image = Image.open(uploaded).convert("RGB")

            st.image(
                image,
                caption="Uploaded Leaf Image",
                use_container_width=True
            )

            st.caption(
                "Tip: Use a clear, well-lit image with the leaf in focus."
            )

            if st.button(
                "⚡ Analyze with AI",
                type="primary",
                use_container_width=True
            ):

                if predictor is None:
                    st.error(
                        "Model not available. Train the model first."
                    )
                else:
                    try:
                        with st.spinner(
                            "Analyzing plant image..."
                        ):
                            result = predictor.predict(image)

                        st.session_state.active_result = result
                        st.session_state.active_image = image

                        save_detection(
                            uploaded.name,
                            result["disease"],
                            result["confidence"]
                        )

                        st.success("AI analysis completed!")

                    except Exception as error:
                        st.error(f"Prediction error: {error}")

    with right:

        st.markdown("### AI Detection Result")

        result = st.session_state.active_result

        if result:

            label = result["disease"]
            confidence = result["confidence"]

            info = get_recommendations(label)

            healthy = "healthy" in label.lower()

            st.markdown(
                f"""
                <div class="diagnosis-card">
                    <div class="diagnosis-type">
                        {"🌿 HEALTHY CLASSIFICATION" if healthy else "⚠️ CONDITION DETECTED"}
                    </div>
                    <h2>{format_disease_name(label)}</h2>
                    <p>{info["type"]}</p>
                    <div class="confidence-number">
                        {confidence * 100:.2f}%
                    </div>
                    <p>Model confidence</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.progress(confidence)

            st.markdown("#### Top AI Predictions")

            prediction_df = pd.DataFrame(
                result["top_predictions"]
            )

            prediction_df["class"] = (
                prediction_df["class"].map(format_disease_name)
            )

            prediction_df["confidence"] = (
                prediction_df["confidence"] * 100
            ).round(2)

            st.dataframe(
                prediction_df,
                use_container_width=True,
                hide_index=True
            )

            if confidence < 0.60:
                st.warning(
                    "Low confidence. Please upload another clear image "
                    "and seek expert confirmation."
                )

            display_recommendations(result)

        else:
            st.info(
                "Upload an image and click Analyze with AI "
                "to display the diagnosis."
            )


# ------------------------------------------------
# DISEASE ANALYSIS
# ------------------------------------------------

elif page == "Disease Analysis":

    header(
        "Detailed Disease Analysis",
        "Review the latest AI prediction and image."
    )

    result = st.session_state.active_result
    image = st.session_state.active_image

    if result:

        c1, c2 = st.columns(2)

        with c1:
            st.markdown("### Input Scan")
            st.image(image, use_container_width=True)

        with c2:
            st.markdown("### AI Diagnosis")
            st.markdown(
                f"""
                <div class="diagnosis-card">
                    <h2>{format_disease_name(result["disease"])}</h2>
                    <h1>{result["confidence"] * 100:.2f}%</h1>
                    <p>Prediction confidence</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("### Diagnosis Summary")

        info = get_recommendations(result["disease"])

        st.write(info["description"])

        st.markdown("### Top prediction distribution")

        top_df = pd.DataFrame(result["top_predictions"])

        top_df["class"] = top_df["class"].map(format_disease_name)

        fig = px.bar(
            top_df,
            x="class",
            y="confidence",
            title="Top Model Predictions",
            labels={
                "class": "Plant Condition",
                "confidence": "Probability"
            },
            color="confidence",
            color_continuous_scale="Greens"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.info(
            "Visual disease severity is not calculated by classification "
            "confidence. A separate validated lesion-segmentation model "
            "is required to estimate affected leaf area."
        )

    else:
        st.info("Run an image detection first.")


# ------------------------------------------------
# TREATMENT & PREVENTION
# ------------------------------------------------

elif page == "Treatment & Prevention":

    header(
        "Treatment & Prevention Guide",
        "Explore practical plant health management information."
    )

    result = st.session_state.active_result

    if result:

        data = get_recommendations(result["disease"])

        st.markdown(
            f"## {format_disease_name(result['disease'])}"
        )

        st.write(data["description"])

        display_recommendations(result)

    else:
        st.info(
            "Analyze a plant image first to get condition-specific guidance."
        )

    st.markdown("### General Plant Care")

    care1, care2, care3 = st.columns(3)

    with care1:
        st.image(get_plant_image("healthy"))
        st.markdown("**Regular monitoring**")
        st.caption("Inspect plants and leaves frequently.")

    with care2:
        st.image(get_plant_image("leaves"))
        st.markdown("**Healthy foliage**")
        st.caption("Avoid prolonged leaf wetness.")

    with care3:
        st.image(get_plant_image("garden"))
        st.markdown("**Garden hygiene**")
        st.caption("Keep growing areas clean.")


# ------------------------------------------------
# HISTORY
# ------------------------------------------------

elif page == "Historical Scan Log":

    header(
        "Historical Scan Log",
        "View previously analyzed plant images."
    )

    records = get_all_detections()

    if records:

        df = pd.DataFrame(
            records,
            columns=[
                "ID", "Image", "Disease",
                "Confidence", "Date"
            ]
        )

        df["Confidence"] = (
            df["Confidence"] * 100
        ).round(2)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Scan History",
            df.to_csv(index=False),
            "plant_scan_history.csv",
            "text/csv"
        )

    else:
        st.info("No historical scans available.")


# ------------------------------------------------
# ANALYTICS
# ------------------------------------------------

elif page == "Analytics":

    header(
        "Plant Health Analytics",
        "Analyze disease detection statistics and confidence."
    )

    records = get_all_detections()

    if records:

        df = pd.DataFrame(
            records,
            columns=[
                "ID", "Image", "Disease",
                "Confidence", "Date"
            ]
        )

        a, b = st.columns(2)

        with a:

            distribution = df["Disease"].value_counts()

            fig = px.pie(
                names=distribution.index,
                values=distribution.values,
                hole=0.55,
                title="Condition Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        with b:

            fig = px.histogram(
                df,
                x="Confidence",
                nbins=10,
                title="Prediction Confidence Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Detection Summary")

        st.metric("Total Records", len(df))

        st.metric(
            "Average Confidence",
            f"{df['Confidence'].mean() * 100:.2f}%"
        )

    else:
        st.info("Analytics will appear after the first prediction.")


# ------------------------------------------------
# SETTINGS
# ------------------------------------------------

elif page == "Settings":

    header(
        "System Settings",
        "Application and model configuration."
    )

    st.markdown("### Model Information")

    st.write("Architecture: MobileNetV2")
    st.write("Framework: TensorFlow / Keras")
    st.write("Input Size: 224 × 224")
    st.write("Input Channels: RGB")

    if predictor:
        st.success("Model loaded successfully.")
        st.write("Supported Classes:", len(predictor.class_names))
    else:
        st.warning("Model file not found.")

    st.markdown("### Project Information")

    st.write("FloraAI – Plant Disease & Disorder Detector")
    st.write("Version 1.0.0")


# ------------------------------------------------
# FOOTER
# ------------------------------------------------

st.markdown(
    """
    <div class="footer">
        🌿 FloraAI Plant Intelligence System
        <br>
        AI-assisted screening. Confirm diagnoses with qualified
        agricultural professionals before treatment.
    </div>
    """,
    unsafe_allow_html=True
)
