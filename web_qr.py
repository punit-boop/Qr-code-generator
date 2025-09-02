import streamlit as st
import qrcode
from PIL import Image
import io

st.set_page_config(page_title="QR Code Generator", page_icon="🔗")

st.title("⛶ QR Code Generator")

# Input fields
nam = st.text_input("Name the code (used for saving):", "my_qr")
link = st.text_input("Paste the link:", "https://example.com")

colr = st.color_picker("Choose QR Code color:", "#000000")  # default black
bck = st.color_picker("Choose background color:", "#FFFFFF")  # default white

box = st.number_input("Box size:", min_value=1, max_value=20, value=10)
bordr = st.number_input("Border size:", min_value=1, max_value=10, value=4)

# Placeholders
qr_placeholder = st.empty()
download_placeholder = st.empty()

if st.button("Generate QR Code"):
    # Create QR code
    qr = qrcode.QRCode(
        version=10,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box,
        border=bordr,
    )
    qr.add_data(link)
    qr.make(fit=True)

    # Generate image
    img = qr.make_image(fill_color=colr, back_color=bck)
    img = img.convert("RGB")  # ✅ Convert PilImage to real Pillow Image

    # Show preview
    qr_placeholder.image(img, caption=f"Preview: {nam}.png", use_container_width=True)

    # Save to buffer for download
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()

    # Download button
    download_placeholder.download_button(
        label="📥 Download QR Code",
        data=byte_im,
        file_name=f"{nam}.png",
        mime="image/png",
    )