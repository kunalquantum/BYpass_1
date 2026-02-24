import streamlit as st
import streamlit.components.v1 as components

# Page config
st.set_page_config(layout="wide")

# Hide all Streamlit UI
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
[data-testid="stSidebar"] {display: none;}
[data-testid="stToolbar"] {display: none;}
.block-container {
    padding: 0;
    margin: 0;
}
</style>
""", unsafe_allow_html=True)


# Hardcoded URL
URL = "https://crochet-craft-cloud.lovable.app"


# Fullscreen iframe
components.html(
    f"""
    <iframe src="{URL}"
    style="
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        border: none;
        margin: 0;
        padding: 0;
        overflow: hidden;
    ">
    </iframe>
    """,
    height=1000,
)