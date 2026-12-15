import urllib.request
import webbrowser

response = urllib.request.urlopen("https://is.mbccomputer.co.kr/front/education/course/1956")

html = response.read().decode('utf-8')

print(html)

webbrowser.open_new(url)