import csv
import os

import dotenv

from ghostfolio import Ghostfolio

dotenv.load_dotenv()

client = Ghostfolio(token=os.environ["GF_API_TOKEN"], host=os.environ["GF_API_URL"])
holdings = client.holdings("max")

props = ["symbol", "name", "marketPrice", "quantity", "valueInBaseCurrency"]
res = []
for h in holdings["holdings"]:
    res.append({prop: h[prop] for prop in props})

with open("holdings.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=props)
    writer.writeheader()
    writer.writerows(res)

