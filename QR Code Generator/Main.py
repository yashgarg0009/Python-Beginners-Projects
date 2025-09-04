# Simple QR Code Generator in Python
# This project generates a basic QR code from any given link.
# (No extra designs, colors, or borders are applied — just the simplest form.)

import qrcode as qr
link = input("Paste the link of which you have to Generate QR code : ")
img = qr.make(link)
img.save("Yash_Youtube.png")
