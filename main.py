import streamlit as st

st.markdown("""
<style>
.stApp {
    background-color: #e8f5e9;
}
</style>
""", unsafe_allow_html=True)

name = st.text_input(" enter your name ")

st.title("BMI CALCULATERE ")
heigth = st.number_input("Enter your height : ",min_value=0.5,max_value=2.5,value=1.7)
weigth = st.number_input("Enter your weigth : ",min_value=10.0,max_value=300.0,value=70.0)

if st.button("calculate BMI"):
    bmi = weigth / (heigth **2)

    st.metric("Your BMI " , round(bmi ,2))

    if bmi < 18.5:
        st.warning("underweigth")
    elif bmi < 25.0:
        st.success("perfect")
    elif bmi < 30.0 :
        st.warning("overweight")
    else :
        st.error("obsity")


st.write("Complete")