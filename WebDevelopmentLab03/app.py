import streamlit as st
from Home_Page import *
from Weather_Page import *

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Weather"])

if page == "Home":
    Home_Page()
elif page == "Weather":
    Weather_Page()
