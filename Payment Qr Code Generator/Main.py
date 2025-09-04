# This project allows users to generate QR codes for UPI payments (like Fampay, Paytm, etc.) by simply entering their UPI ID.
# The script automatically creates QR codes based on the UPI payment URL format, saves them as images, and displays them for scanning.

import qrcode

# taking UPI id from user to generate its QR Code 
upi = input("Enter your UPI id to generate its Qr Code for taking payments : ")

# upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE
# defining the payment URL based on the format given above which includes payment apps and all you can modify these URL's based on the apps you use 

fampay_url = f'upi://pay?pa={upi}&pn=Recepient%20Name&mc=1234'
paytm = f'upi://pay?pa={upi}&pn=Recepient%20Name&mc=1234'

# Making URL for given apps url 
fampay_qrcode = qrcode.make(fampay_url)
paytm_qrcode = qrcode.make(paytm)

fampay_qrcode.save('Fampay Qr Code.png')
paytm_qrcode.save(('Paytm QR COde.png'))

#Displaying the Qr Codes

fampay_qrcode.show()
paytm_qrcode.show()

# The QR CODE made with this program are 100% real and you can do payment with them 