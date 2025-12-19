import requests # request something like we're on a browser
from sys import argv

for password in range(argv[1],argv[:1]):
    # api
    url = f'https://api.pwnedpasswords.com/range/{password}'
    res = requests.get(url)
