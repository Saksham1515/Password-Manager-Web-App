import streamlit as st
from password_utils import encrypt_password, decrypt_password, load_passwords, save_passwords

st.set_page_config("🔐 Password Manager", layout="centered")

st.title("🔐 Password Manager")

# Load stored data
password_data = load_passwords()

# Tabs for interaction
tab1, tab2, tab3 = st.tabs(["➕ Add Password", "🔍 View/Search", "🗑️ Delete"])

with tab1:
    st.subheader("Add a New Entry")
    website = st.text_input("Website / App Name")
    username = st.text_input("Username / Email")
    password = st.text_input("Password", type="password")

    if st.button("Save"):
        if website and username and password:
            encrypted_pass = encrypt_password(password)
            password_data[website] = {"username": username, "password": encrypted_pass}
            save_passwords(password_data)
            st.success(f"Saved entry for {website} ✅")
        else:
            st.warning("Please fill all fields.")

with tab2:
    st.subheader("Search or View Passwords")
    query = st.text_input("Search by Website")
    filtered = {k: v for k, v in password_data.items() if query.lower() in k.lower()} if query else password_data

    if filtered:
        for site, creds in filtered.items():
            st.write(f"**🔗 {site}**")
            st.write(f"- Username: `{creds['username']}`")
            st.write(f"- Password: `{decrypt_password(creds['password'])}`")
            st.markdown("---")
    else:
        st.info("No matching entries found.")

with tab3:
    st.subheader("Delete Entry")
    site_to_delete = st.selectbox("Select Website", list(password_data.keys()) if password_data else [])

    if st.button("Delete"):
        if site_to_delete:
            del password_data[site_to_delete]
            save_passwords(password_data)
            st.success(f"Deleted {site_to_delete} ❌")

# Export Option
st.sidebar.header("📤 Export Encrypted Data")
if st.sidebar.button("Download .txt file"):
    save_passwords(password_data)
    with open("secrets.txt", "rb") as f:
        st.sidebar.download_button("Download Encrypted File", f, file_name="secrets.txt")
