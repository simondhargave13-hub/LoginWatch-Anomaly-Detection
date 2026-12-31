
import streamlit as st
import os
import io
import zipfile


# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ZIP model path
#ZIP_PATH = os.path.join(BASE_DIR, "loginwatch_iam_model.pkl.zip")
# Instead of just listing all files, filter the list
model_files = [f for f in all_found_files if f.endswith('.pkl') and not f.startswith('__MACOSX')]


st.set_page_config(
    page_title="LoginWatch Anomaly Detection",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 Login Activity Prediction")

# Check ZIP file
if not os.path.exists(ZIP_PATH):
    st.error("Model ZIP file not found!")
    st.write("Expected location:", ZIP_PATH)
    st.stop()


@st.cache_resource
def load_model():

    with zipfile.ZipFile(ZIP_PATH, "r") as z:

        files = [
            f for f in z.namelist()
            if not f.endswith("/")
        ]

        model_files = [
            f for f in files
            if f.lower().endswith(
                (".pkl", ".joblib", ".sav")
            )
        ]

        if len(model_files) == 0:
            raise FileNotFoundError(
                f"No model found inside ZIP. Files: {files}"
            )

        if len(model_files) > 1:
            raise ValueError(
                f"Multiple model files found: {model_files}"
            )

        model_data = z.read(model_files[0])

        model = joblib.load(io.BytesIO(model_data))

        return model


# Load model
try:
    model = load_model()

    st.success("Model loaded successfully!")

except Exception as e:
    st.error("Model loading failed.")
    st.exception(e)
    st.stop()


st.write("Enter the required details below.")

st.info(
    "Model is ready. Prediction input fields "
    "will be configured next."
)

