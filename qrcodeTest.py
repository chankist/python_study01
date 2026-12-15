import qrcode

url="https://naver.com"

data = qrcode.make(url)

data.save("qrcode.png")