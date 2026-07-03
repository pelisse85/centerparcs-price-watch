from playwright.sync_api import sync_playwright
import re

URL = "https://www.centerparcs.fr/fr-fr/partenaire-macif_sck?market=fr&language=fr&c=CPE_SINGLECLICK_ONE&univers=cpe&type=SINGLECLICK_ONE&item=967&currency=EUR&group=housing&sort=popularity_housing&asc=asc&page=1&nb=10&displayPrice=default&dateuser=1&facet[DATE]=2026-07-11&facet[DATEEND]=2026-07-14&facet[COUNTRYSITE][]=l2_BD&facet[PROMOCODE][portalCode]=macif_b2c"

LAST_FILE = "last_price.txt"


def get_price():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(URL, timeout=60000)
        page.wait_for_timeout(8000)  # laisse le temps au JS de charger

        text = page.content()

        browser.close()

        # cherche les prix type "1 234 €" ou "1234€"
        prices = re.findall(r"(\d[\d\s]{2,6})\s?€", text)

        cleaned = []
        for p in prices:
            cleaned.append(int(p.replace(" ", "")))

        if not cleaned:
            return None

        # on prend le plus élevé = souvent le total séjour
        return max(cleaned)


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

print("Current:", current)
print("Last:", last)

if current and last and current != last:
    print("PRICE CHANGED!")

save_last(current)
