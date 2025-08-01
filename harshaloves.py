import streamlit as st

st.write("Use Capitel latters")
st.write("_")
st.write("HARSHA LOVES")

# Create a text input with a button
user_input = st.text_input("kak buli vba?-:")

if 'submitted' not in st.session_state:
    st.session_state.submitted = False

if st.button("Submit"):
    st.session_state.submitted = True

if st.session_state.submitted:
    if user_input == "JUGANWITA":
        st.success("jna hoisa a")
    else:
        st.error("Eko njna ja")