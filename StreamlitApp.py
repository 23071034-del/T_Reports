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

st.image("https://www.google.com/imgres?q=wallpaper&imgurl=https%3A%2F%2Fimages.unsplash.com%2Fphoto-1502989642968-94fbdc9eace4%3Ffm%3Djpg%26q%3D60%26w%3D3000%26auto%3Dformat%26fit%3Dcrop%26ixlib%3Drb-4.1.0%26ixid%3DM3wxMjA3fDB8MHxjb2xsZWN0aW9uLXBhZ2V8MnwxMDY1OTc2fHxlbnwwfHx8fHw%253D&imgrefurl=https%3A%2F%2Funsplash.com%2Fcollections%2F1065976%2Fwallpapers&docid=oqhyzBWqtE5wgM&tbnid=4-zVeIaIjRc8CM&vet=12ahUKEwjWj43X2f6VAxV6TWwGHS2bLgAQnPAOegQIORAA..i&w=3000&h=4494&hcb=2&ved=2ahUKEwjWj43X2f6VAxV6TWwGHS2bLgAQnPAOegQIORAA", caption="sample image", use_column_width=True)

st.video("https://youtu.be/yKc_OiYWOXU?si=CgwGa_HOWXGP_GQ8")