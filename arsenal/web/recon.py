import requests
import sys
import re

tinta = sys.argv[1]  # ex: http://tinta-lab

# A1
r = requests.get(tinta)

print("Cod HTTP:", r.status_code)  # Output cu codul HTTP (200 daca totul este OK)

print("Server:", r.headers.get("Server"))  # Versiunea serverului

print("X-Powered-By:", r.headers.get("X-Powered-By"))

# A2
r = requests.get(tinta + "/robots.txt")

if r.status_code == 200:  # Daca HTTP 200 (OK)
    print("robots.txt gasit:")
    print(r.text)

    # Dintr-un string fac o lista de linii
    for linie in r.text.splitlines():

        # Daca se gaseste "Disallow:" in linie
        if "Disallow:" in linie:
            print(linie)

else:
    # In caz de alt cod HTTP
    print("robots.txt nu exista")

# A3

cuvinte = [
    "admin",
    "login",
    "backup",
    "config",
    "test",
    "uploads",
    "phpmyadmin"
]  # parcurgerea folosind aceasta lista

gasite = []

# iteratie pentru fiecare element din lista de cuvinte
for c in cuvinte:

    # se cauta calea
    r = requests.get(tinta + "/" + c)

    # Cand requestul raspunde cu 200 OK
    if r.status_code == 200:
        gasite.append(c)

    # Forbidden
    elif r.status_code == 403:
        print("interzis (interesant):", c)

print("gasite:", gasite)

# A4

r = requests.get(tinta + "/")

# extragerea valorilor href
linkuri = re.findall(r'href="([^"]+)"', r.text)

# eliminarea duplicatelor
print(set(linkuri))