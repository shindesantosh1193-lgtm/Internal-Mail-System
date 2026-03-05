import streamlit as st

# Store users and mails
if "users" not in st.session_state:
    st.session_state.users = {}

st.title("📧 Internal Mail System")

menu = st.sidebar.selectbox(
    "Select Option",
    ["Create User", "Send Mail", "View Inbox"]
)

# Create User
if menu == "Create User":

    st.header("Create New User")

    username = st.text_input("Enter Username")

    if st.button("Create User"):

        if username in st.session_state.users:
            st.warning("User already exists")

        else:
            st.session_state.users[username] = []
            st.success("User created successfully")

# Send Mail
elif menu == "Send Mail":

    st.header("Send Mail")

    sender = st.selectbox("Sender", list(st.session_state.users.keys()))
    receiver = st.selectbox("Receiver", list(st.session_state.users.keys()))

    subject = st.text_input("Subject")
    message = st.text_area("Message")

    if st.button("Send Mail"):

        mail = {
            "sender": sender,
            "subject": subject,
            "message": message
        }

        st.session_state.users[receiver].append(mail)

        st.success("Mail Sent Successfully")

# View Inbox
elif menu == "View Inbox":

    st.header("Inbox")

    user = st.selectbox("Select User", list(st.session_state.users.keys()))

    mails = st.session_state.users[user]

    if len(mails) == 0:
        st.info("Inbox is empty")

    else:
        for mail in mails:
            st.subheader("From: " + mail["sender"])
            st.write("Subject:", mail["subject"])
            st.write("Message:", mail["message"])
            st.write("---")