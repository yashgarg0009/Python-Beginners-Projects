# Advanced QR Code Generator with Custom Styles
# This project generates a styled QR code from any given link.
# Features: error correction, box size, border customization, and colored QR codes.

import qrcode as qr
from PIL import Image

qr = qr.QRCode(version=1, error_correction = qr.constants.ERROR_CORRECT_H, box_size = 10, border = 5, )


link = input("Paste the link of which you have to Generate QR code : ")
qr.add_data(link)
qr.make(fit=True)
img = qr.make_image(fill_color="red", back_color="black")
img.save("Yashchannel.png")