import requests
import bs4
import lxml

response = requests.get('https://soft98.ir/')

soup = bs4.BeautifulSoup(response.text, 'lxml')

elements = soup.find_all('img', 'abddi')

srcs = [element.get('src') for element in elements]

print(srcs)

for src in srcs:
    with open(f'jalase_52,53,54,55_{src.split("/")[-1]}', 'wb') as f:
        f.write(requests.get(src).content)

