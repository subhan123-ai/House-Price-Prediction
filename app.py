import streamlit as st
import pandas as pd
import pickle
import os
with open("house_model.pk1","rb")as file:
    model=pickle.load(file)
st.title("House Price Prediction")
if "history" not in st.session_state:
    st.session_state.history=[]
    if os.path.exists("Prediction_History.csv"):
        try:
            old_data=pd.read_csv("Prediction_History.csv")
            st.session_state.history=old_data.to_dict("records")
        except pd.errors.EmptyDataError:
            st.session_state.history=[]
    else:
        st.session_state.history=[]
st.write("Enter House Details")
area=st.text_input("Enter House Area")
st.caption("Area must be between 100 and 10000.")
bedrooms=st.text_input("Enter number of Bedrooms")
st.caption("Bedrooms must be between 1 and 20.")
bathrooms=st.text_input("Enter numbers of Bathrooms")
st.caption("Bathrooms must be between 1 and 15.")
age=st.text_input("Enter House Age")
st.caption("House Age must be between 1 and 100.")
if st.button("Predict Price"):
    try:
        area=int(area)
        bedrooms=int(bedrooms)
        bathrooms=int(bathrooms)
        age=int(age)
        if not (100 <= area <= 10000):
            st.error("Invalid Area!")
        elif not (1 <= bedrooms <= 20):
            st.error("Invalid Bedrooms!")
        elif not (1 <= bathrooms <= 15):
            st.error("Invalid Bathrooms!")
        elif not (0 <= age <= 100):
            st.error("Invalid House Age:")
        else:
            input_data=pd.DataFrame(
                [[area,bedrooms,bathrooms,age]],
                columns=[["Area","Bedroooms","Bathrooms","Age"]]
                )
            prediction=model.predict(input_data)[0]
            st.success(f"Predicted Price is: Rs.{prediction:,.2f}")
            record={
                "Area":area,
                "Bedrooms":bedrooms,
                "Bathrooms":bathrooms,
                "Age":age,
                "Predicted Price":round(prediction,2)
                }
            st.session_state.history.append(record)
            history_df=pd.DataFrame(st.session_state.history)
            history_df.to_csv("Prediction_History.csv",index=False)
    except ValueError:
            st.error("Please enter valid whole numbers!")
st.header("Prediction History")
if st.session_state.history:
    history_df=pd.DataFrame(st.session_state.history)
    st.dataframe(history_df)
    total=len(history_df)
    average=round(history_df["Predicted Price"].mean(),2)
    highest=history_df["Predicted Price"].max()
    lowest=history_df["Predicted Price"].min()
    col1,col2=st.columns(2)
    col1.metric("Total Predictions:",total)
    col2.metric("Average Price is:",f"Rs.{average:,.2}")
    col3,col4=st.columns(2)
    col3.metric("Highest Price is:",f"Rs.{highest:,.2}")
    col4.metric("Lowest Price is:",f"Rs.{lowest:,.2}")
    st.header("House Price Chart")
    st.bar_chart(
        history_df,
        x="Area",
        y="Predicted Price"
        )
    csv=history_df.to_csv(index=False)
    st.download_button(
        label="Download Prediction History",
        data=csv,
        file_name="Predcition_History.csv",
        mime="text/csv"
        )
    if st.button("Clear History"):
        st.session_state.history=[]
        if os.path.exists("Prediction_History.csv"):
            os.remove("Prediction_History.csv")
        st.rerun()
else:
    st.info("No Prediction History Available.")
    
