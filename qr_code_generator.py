import qrcode

data = input('Enter the text or URL to be converted to a QR code: ').strip()
file_name = input('Enter the file name: ').strip()

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4
)
qr.add_data(data)
img = qr.make_image(fill_color="black", back_color="white")

img.save(file_name)

print(f'QR code saved as {file_name}')
