import base64
import urllib.parse
import os

with open('ecommerce_schema.dbml', 'r') as f:
    dbml = f.read()

# Base64 encode the string
b64 = base64.b64encode(dbml.encode('utf-8')).decode('utf-8')

# URL encode
c = urllib.parse.quote(b64)

# Build URL
url = f"https://dbdiagram.io/d?c={c}"

# Open in browser
print(f"Opening {url}")
os.system(f'open "{url}"')
print('Opened diagram in browser! You can share that URL directly.')
