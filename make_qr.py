import sys
import qrcode
from qrcode.constants import ERROR_CORRECT_H

if len(sys.argv) != 2:
    raise SystemExit('Usage: python make_qr.py https://USERNAME.github.io/memory-2032/')
url = sys.argv[1].strip()
qr = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_H, box_size=30, border=5)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color='black', back_color='white').convert('RGB')
img.save('QR-memory-2032.png', dpi=(1200, 1200))
print('Created QR-memory-2032.png for:', url)
