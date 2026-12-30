import streamlit as st
import joblib
import zipfile
import os
import io

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ZIP model path
zip_path = os.path.join(BASE_DIR, "loginwatch_iam_model.zip")

# Load model directly from ZIP
@st.cache_resource
def load_model():
    with zipfile.ZipFile(zip_path, "r") as z:
        files = [
            f for f in z.namelist()
            if not f.endswith("/")
        ]

        st.write("Files found inside ZIP:", files)

        model_files = [
            f for f in files
            if f.lower().endswith((".pkl", ".joblib", ".sav"))
        ]

        if len(model_files) == 0:
            raise FileNotFoundError(
                "No model file found inside ZIP. "
                f"Files available: {files}"
            )

        if len(model_files) > 1:
            raise ValueError(
                f"Multiple model files found: {model_files}. "
                "Please identify the correct model."
            )

        model_data = z.read(model_files[0])
        return joblib.load(io.BytesIO(model_data))


st.title("Login Activity Prediction")

try:
    model = load_model()
    st.success("Model loaded successfully!")

except Exception as e:
    st.error(f"Model loading failed: {e}")
    st.stop()

st.write("Enter the required details below.")

st.info("Model is ready. Prediction input fields will be configured next.")
