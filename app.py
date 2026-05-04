import streamlit as st
import os

st.set_page_config(page_title="CPWD Engineers Association")

st.title("CPWD Engineers Association")

# --------- CATEGORY SELECTION ---------
category = st.radio(
    "Select Category",
    ["Seniority", "MACP", "Promotion", "Transfers"]
)

# --------- SENIORITY ---------
if category == "Seniority":
    st.subheader("Seniority Options")

    option = st.selectbox("Choose", ["JCP"])

    if option == "JCP":
        file_path = r"C:\Users\divya\Downloads\JCP.pdf"

        if os.path.exists(file_path):
            with open(file_path, "rb") as f:
                st.download_button(
                    label="Download JCP PDF",
                    data=f,
                    file_name="JCP.pdf",
                    mime="application/pdf"
                )
        else:
            st.error("PDF not found")


# --------- MACP ---------
elif category == "MACP":
    file_path = "pdfs/macp.pdf"

    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            st.download_button(
                label="Download MACP PDF",
                data=f,
                file_name="MACP.pdf",
                mime="application/pdf"
            )
    else:
        st.error("PDF not found")


# --------- PROMOTION ---------
elif category == "Promotion":
    file_path = "pdfs/promotion.pdf"

    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            st.download_button(
                label="Download Promotion PDF",
                data=f,
                file_name="Promotion.pdf",
                mime="application/pdf"
            )
    else:
        st.error("PDF not found")


# --------- TRANSFERS ---------
elif category == "Transfers":
    file_path = "pdfs/transfer.pdf"

    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            st.download_button(
                label="Download Transfers PDF",
                data=f,
                file_name="Transfers.pdf",
                mime="application/pdf"
            )
    else:
        st.error("PDF not found")