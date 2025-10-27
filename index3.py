
import streamlit as st
import requests

# HEADER SECTION
st.header("Request Module in Python")
st.write("""
The **requests module** is a Python library used to send HTTP requests and interact with web APIs.
It allows your program to get data, send data, and communicate with servers easily without using complex networking code.
""")

st.subheader("Common Methods")
st.write("""
- **GET()** – Fetches data from a server.  
- **POST()** – Sends data to a server.  
- **PUT()** – Updates data on the server.  
- **DELETE()** – Deletes data from a server.  
- **HEAD()** – Similar to GET but returns only headers.  
- **PATCH()** – Partially updates data on the server.
""")

# JSON SECTION
st.header("JSON in Python")
st.write("""
**JSON (JavaScript Object Notation)** is a lightweight format used to store and exchange data between client and server.  
In Python, you can use the built-in **json** module to read and write JSON data easily.
""")

st.markdown("###### It helps to:")
st.write("""
- Convert JSON data → Python objects  
- Convert Python objects → JSON data
""")

st.subheader("Common JSON Methods")
st.write("""
- json.loads() - Converts JSON string to Python dictionary  
- json.dumps() - Converts Python dictionary to JSON string  
- json.load() - Reads JSON data from a file  
- json.dump() - Writes JSON data to a file
""")

st.divider()
st.code('''
import requests as r

def register_user():
    username = input("Enter username: ")
    password = input("Enter password: ")
    confirm_password = input("Enter confirm password: ")
    email = input("Enter email: ")

        print("Passwords do not match!")
        return

    users = r.get("http://localhost:4000/posts").json()
    for user in users:
        if user["username"] == username:
            print("Username already exists!")
            register_user()
            

    data = {
        "username": username,
        "password": password,
        "conformpassword": confirm_password,
        "email": email
    }

    res = r.post("http://localhost:4000/posts", json=data)
    print("User registered successfully!")
    print(res.text)


register_user()''')

st.header("User Registration Example using Requests & JSON")

# USER INPUT FORM
username = st.text_input("Enter Username")
password = st.text_input("Enter Password", type="password")
confirm_password = st.text_input("Confirm Password", type="password")
email = st.text_input("Enter Email")

if st.button("Register"):
    if password != confirm_password:
        st.error("Passwords do not match!")
    elif username == "" or email == "":
        st.warning(" Please fill all details!")
    else:
        try:
            # Fetch existing users
            users = requests.get("http://localhost:4000/posts").json()
            for user in users:
                if user["username"] == username:
                    st.warning("Username already exists!")
                    st.stop()

            # Prepare new user data
            data = {
                "username": username,
                "password": password,
                "email": email
            }

            # Send POST request to save user
            res = requests.post("http://localhost:4000/posts", json=data)

            if res.status_code == 201:
                st.success("User registered successfully!")
                st.json(data)
            else:
                st.error(" Failed to register user. Please check your JSON server.")

        except Exception as e:
            st.error(f"Error: {e}")

