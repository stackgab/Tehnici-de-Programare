import requests
import sys
import json
import re

tinta = sys.argv[1]

# A1 
r = requests.get(tinta)
print("Cod HTTP:", r.status_code)
print("Server:", r.headers.get("Server"))
print("X-Powered-By:", r.headers.get("X-Powered-By"))

# A2 - robots.txt
r = requests.get(tinta + "/robots.txt")
if r.status_code == 200:
    print("robots.txt gasit:")
    print(r.text)
    for linie in r.text.splitlines():
        if "Disallow" in linie:
            print(linie)
else:
    print("robots.txt nu exista")

# A3 
cuvinte = ["admin", "login", "backup", "config", "test", "uploads", "phpmyadmin"]
gasite = []
for c in cuvinte:
    r = requests.get(tinta + "/" + c + "/")
    if r.status_code == 200:
        gasite.append(c)
    elif r.status_code == 403:
        print("Interzis (interesant):", c)
print("gasite:", gasite)

# A4 
r = requests.get(tinta + "/")
linkuri = re.findall(r'href="([^"]+)"', r.text)
print(set(linkuri))

# A7 
fisa = {
    "tinta": tinta,
    "server": requests.get(tinta).headers.get("Server"),
    "directoare": gasite
}
with open("arsenal/web/fisa.json", "w", encoding="utf-8") as f:
    json.dump(fisa, f, indent=4, ensure_ascii=False)
print("fisa salvata:", fisa)
