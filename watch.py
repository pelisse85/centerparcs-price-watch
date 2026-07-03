import requests
from bs4 import BeautifulSoup

URL = "https://www.centerparcs.fr/booking/step?hash=BrTwFhtmc6BQjanfbxFIGdCNSC37fDZGgPlFuyPOHZjmodDk7WlHLj9KP67Ku7RkxtZjIIbqs0x2CtkWptibie%2BgP%2BHQpeAZUsGsJLcycIgMofMeVThz3lMMuZYe0OBtnlQQiDMKnChD7Ab90qV3iZxD4DSfuqVRt%2BPprOWhCztPCJ%2BjS4aJU33u9FyvXEWpv8IJiPIy3kVU/jZ7%2BK1ASpRFx4I8kJ0V%2BbLp1O4Eww4kctGA5JRkrnodK4Thi3hEZoKl5z5uHOZAro2KR8UYpCAeIpDVWXsGn0jSOsIBRi0rfP73rJtV1/OvRTdbMy%2BzLI3an%2BLFNIpqVO3VItqgJgoB4Lo3e7swso2NwUkhBV%2BKu2f%2BZVEwVrHnLWl1oOgsHjvUKpWPiPZJBtLxP1%2BUSBWN3OW6iKts9J73hByOUSsOnigpJGwobDDf8aUp/VSSQ48XX9KLiL%2B7zbJKM5L3M6Zp9aCYeS6zP4vvCbi2po5FXZUKsw4O/G4R1rZD9jYsrGO4cygWr5MZtkTkdO7hDX47mv6PHW6aKej%2B2yUT8GYUE2DveU6Ku4BxJab%2BI2nQsdzHUdFnd6lNk/mRtUulMSdQwII2roBTsNxuKuyRkAkwKUSG8E6e9n1Ufl9PI0BiMnqEVAVzOrF2IiCKaUlMcPN1TpPb%2BuZuP5m9Rb/HbeserHua9JGED4pZj3NozkBIltulzG97T4eWzZsh/4PXx1MQYTR%2B1H5gq2tDdTftURGe1zdoqV%2BWA7KHnB82gwKb6qJD1X6NfbAyuG6j9p1u5QYKwg9sUHj0R09di/naGTmGlst%2BwnV7mGwGgosSx4yJYdUsx/7eQYn9FGn4jpOleXQkH0xW/IhXHH5QgOHjxfKMC6bEVYMW9P1%2BzKo6fEu%2B6c7aIvBj3BBet98nruiMht1Dsfng1pG0uwlOia7eTJoq%2BaTIwpFD2gv5SuI%2B/W%2BLWvG6jF7V4iM/WC09MP1zmpymt4QYtvvOf/YtBUCzeqaJgHKWWuv7dwYnKfVNgwrF1PUeKlIMPaFOGDSy4Xunr5huwrM7fKSlnUVJfvbzz/CFrGFIHAMrm%2BJIKjJ99vLrLyLr6ne4KMeF3hYTOBTorqN3t1CjV9x5JnsCoLM/Q4g48TPsz3l0fVUOuQWNqSp4AfqmC3HNiWb3GroT%2BaQrfBkkZAxFklRgpxZ2bM3EYvs12r3pBZBpoNBLBdK5UpJxAOF/NhFBE34JyoHIl%2BY03D4sV5amy8W8DOX2Drx9L3oQQJUBKVuhgE4t4aCHMbzOt9j/zEkPYsVbZOQfGf8QP3gQILcXJKUKSKrcjPqUJs4aId9N1w8UgpUK%2BMJFCiYJ%2BiW%2BhyFL19KJXxl2CK/fL0u0eILZpD0txyOEZfvqhnExnP9lyZWkSpkTUIhtKh8LmoMixj3DCxz3UWIm5HF9wwcS2QsNXWeF171MlRRwp/oohlXFcHSdTwUnJVnaIhUMl8qolKGLGw%2BsHKiKCyGTE5dm0pW%2BIj2SOHw8YotxKYWWAlUpZ4flHTZwCa04ERWQLP1qXISZG1KIGjTbWgGEdigzWBs1NACROGvlclU2aWI9h0PwZWG7YUaNYU5nZTPO2mlLqyC6zUlL4WXtVlOzimvG0lgdNhvqDC3%2Bk8zvPC9Hg5IsQrsfqA%3D%3D#serviceslocation"
LAST_FILE = "last_price.txt"

def get_price():
    r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(r.text, "html.parser")

    text = soup.get_text()

    # recherche simple d'un prix (€)
    import re
    prices = re.findall(r"(\d{3,5})\s?€", text)

    if not prices:
        return None

    return min([int(p) for p in prices])

def load_last():
    try:
        return int(open(LAST_FILE).read())
    except:
        return None

def save_last(price):
    with open(LAST_FILE, "w") as f:
        f.write(str(price))

current = get_price()
last = load_last()

print("Current:", current, "Last:", last)

if current and last and current != last:
    print("PRICE CHANGED!")

save_last(current)
