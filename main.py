import bs4 as bs
import requests
import pickle

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
html = requests.get('https://en.wikipedia.org/wiki/List_of_S%26P_500_companies', headers=headers)
soup = bs.BeautifulSoup(html.text, 'html.parser')
tickers = []
table = soup.find('table', {'id': 'constituents'})
rows = table.find_all('tr')[1:]
for row in rows: 
    tds = row.find_all('td')
    if tds:
        ticker = tds[0].text.strip()
        tickers.append(ticker)

with open('snp500.pickle', 'wb') as f:
    pickle.dump(tickers,f)