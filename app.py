import streamlit as st
import pandas as pd

st.title('Titanic Survival Data Analysis')

# Load the data
try:
    data = pd.read_csv('titanic.csv')
    st.write("Data loaded successfully!")

    # Display the raw data
    if st.checkbox('Show raw data'):
        st.subheader('Raw data')
        st.write(data)

    # Display a bar chart of survival counts
    st.subheader('Survival Counts')
    survival_counts = data['Survived'].value_counts()
    st.bar_chart(survival_counts)

    st.write("0 = Not Survived, 1 = Survived")

except FileNotFoundError:
    st.error("The file 'titanic.csv' was not found. Please make sure it is in the same directory as the app.")
except Exception as e:
    st.error(f"An error occurred: {e}")
