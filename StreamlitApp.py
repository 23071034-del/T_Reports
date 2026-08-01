import streamlit as st
import pandas as pd 

st.title("What's on your mind today?")
input_text= st.text_input("Ask anything")


name= st.text_input("Enter your name...")
if st.button("Greet"):
    st.success(f"Hello, {name}!")


upload_file= st.file_uploader("upload a csv file", type='csv')
if upload_file:
    df= pd.read.csv(upload_file)
    st.dataframe(df)


st.header("This is a Header")
st.subheader("This is a subheader")
st.markdown("**Bold**, *Italic*, 'Code',[Link](https://streamlit.io)")


st.text_area("Write something...")
st.number_input("Pick a num ", min_value =0 , max_value =100)
st.slider("Chosse a range", 0,100)
st.selectbox("select a fruit",["Apple","Banana","Mango"])
st.multiselect("choose toppings", ["cheese", "tomato", "olives"])
st.radio("pick one",["Option A","Option B"])
st.checkbox("I agree to the terms")


option = st.radio("Choose view", ["Show Chart", "Show Table"])
if option == "Show Chart":
    st.write("Chart would appear here")
else: 
    st.write("Table would appear here")

with st.form("login_here"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Login")

    if submitted:
        St.success(f"Welcome, {username}|")

st.image("https://www.pinterest.com/hess3533/wallpapers/", caption="sample image", use_column_width=True)

st.video("https://youtu.be/yKc_OiYWOXU?si=CgwGa_HOWXGP_GQ8")

st.sidebar.title("Navigation")
