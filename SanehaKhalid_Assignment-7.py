import streamlit as st

st.title("Welcome to my Website")
st.header("Please provide your following details:")

name = st.text_input("Enter your name:")

email = st.text_input("Enter your email:")

password = st.text_input("Enter your password:", type="password")

gender = st.radio("Select your gender:", ["Male", "Female"])

birth_date = st.date_input("Select your birth date:")

fav_color = st.color_picker("Select your favorite color:")

submit = st.button("Submit")

if submit:
    if not name or not email or not password:
        st.error("⚠️ Please fill in all required fields (Name, Email, Password).")
    else:
        st.success("✅ Form submitted successfully!")

        st.markdown(
            f"""
            ### 📄 Your Details
            Hello **{name}**,  
            Your email address is **{email}**.  
            You selected **{gender}** as your gender and your date of birth is **{birth_date}**.  
            Your favorite color is shown below:
            """
        )

        st.color_picker("Your selected color:", fav_color, disabled=True)