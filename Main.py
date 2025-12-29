import streamlit as st
import subprocess


st.markdown(
    """
    <h1 style='text-align: center;'>Select a Level</h1>
    """,
    unsafe_allow_html=True
)

st.markdown("""

This Streamlit project is divided into three progressive levels:

- **Level 1**: Covers the fundamentals and basic interactions.
- **Level 2**: Builds on the basics with intermediate features and widgets.
- **Level 3**: Advanced topics, combining everything into a complete application or challenge.

Use the sidebar to navigate between levels and explore the content step by step.  
Perfect for structured, interactive learning!
""")

# Mapping options to file names
file_mapping = {
    "Level 1": "Level1.py",
    "Level 2": "Level2.py",
    "Level 3": "Level3.py",
}
