
import streamlit as st
import socket

st.set_page_config(
    page_title="Port Status Checker",
    page_icon="🔍",
    layout="centered"
)

st.title("🔍 Port Status Checker")
st.write("Check whether an authorized TCP port is Open or Closed.")

st.info(
    "Security Notice: This tool is intended for educational "
    "purposes only. Please test only systems you own or have "
    "explicit permission to access."
)
host = st.selectbox(
    "Select Host",
    ["127.0.0.1", "scanme.nmap.org"]
)

port = st.number_input(
    "Enter Port Number",
    min_value=1,
    max_value=65535,
    value=80,
    step=1
)

if st.button("Check Port"):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex((host, int(port)))

            if result == 0:
                st.success(f"Port {port} is OPEN")
            else:
                st.error(f"Port {port} is CLOSED")

    except socket.gaierror:
        st.warning("Hostname could not be resolved.")

    except OSError as error:
        st.warning(f"Connection error: {error}")

st.divider()

st.subheader("Common Port Numbers")
st.write("22 - SSH")
st.write("80 - HTTP")
st.write("443 - HTTPS")
st.write("8000 - Local Development Server")

st.caption("Only use this tool on systems you own or have permission to test.")
