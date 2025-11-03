import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Streamlit setup
st.set_page_config(page_title="LED Message Board", layout="wide")
st.markdown("<h1 style='text-align:center; color:#f9ed32;'>LED MESSAGE BOARD</h1>", unsafe_allow_html=True)

# Input
message = st.text_input("Type your message:", "HELLO WORLD").upper()

# Grid settings
dot_w, dot_h = 5, 7
dot_size = 0.8
rows, cols = 4, 10
char_space = 1.5

# Colors
ON = "#f9ed32"
OFF = "#3b3c3d"
BG = "#141414"

# Font patterns (A–Z, 0–9, space)
font = {
    "A"
