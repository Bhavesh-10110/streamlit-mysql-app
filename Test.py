import streamlit as st
from mysql import connector
import pandas as pd
conn =connector.connect(
    host="localhost",
    user="root",
    password="Bhavesh@10110",
)
print("Connection Established",conn.is_connected())
cursor=conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS Student_Test")
conn =connector.connect(
    host="localhost",
    user="root",
    password="Bhavesh@10110",
    database="Student_Test"
)
cursor=conn.cursor()
print("Connection Established",conn.is_connected())
cursor.execute("CREATE TABLE IF NOT EXISTS Students_T (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), age INT)")
print("Table Created Successfully")
st.set_page_config(page_title="Student Data")
st.sidebar.title("Student")
page=st.sidebar.selectbox(" Go To",("Creation","View","Update","Delete"))


def UserCreate(id, name, age):
    cursor=conn.cursor()
    sql="INSERT INTO Students_T (id, name, age) VALUES (%s, %s, %s)"
    val=(id, name, age)
    cursor.execute(sql, val)
    conn.commit()
def UserData():
    cursor=conn.cursor()
    # cursor.execute("SELECT * FROM Students_T")
    # record=cursor.fetchall()
    # st.table(record)
    df = pd.read_sql("SELECT * FROM Students_T", conn)
    st.dataframe(df)

def UserUpdate(id,name,age):
    cursor=conn.cursor()
    sql="UPDATE Students_T set name=%s,age=%s,id=%s"
    val=(name,age,id)
    cursor.execute(sql,val)
    conn.commit()

def UserDelete(id):
    cursor=conn.cursor()
    sql="DELETE from Students_T where id=%s"
    val=(id,)
    cursor.execute(sql,val)
    conn.commit()



if page=="Creation":  
    st.title("Hello Enter details for creation")
    Id=st.number_input("Enter ID")
    Name=st.text_input("Enter your Name:")
    Age=st.number_input("Enter your Age:")
    if st.button("Submit"):
        UserCreate(Id,Name,Age)
        st.success("User Created Successfully")
    else:
        st.error("Enter Valid Data")
elif page=="View":
    st.title("View Student Data")
    if st.button("View"):
       UserData()
       st.success("Data Viewed Successfully")
    else:
        st.error("Error")
elif page=="Update":
    st.title("Update Student Data")
    Id=st.number_input("Enter ID")
    Name=st.text_input("Enter your Name:")
    Age=st.number_input("Enter your Age:")
    if st.button("Submit"):
        UserUpdate(Id,Name,Age)
        st.success("User Updated Successfully")
    else:
        st.error("Error")
elif page=="Delete":
    st.title("Delete Student Data")
    Id=st.number_input("Enter ID")
    if st.button("Submit"):
        UserDelete(Id)
        st.success("User Deleted Successfully")
    else:
        st.error("Enter Valid Data")