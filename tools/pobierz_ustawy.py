#!/usr/bin/env python3
"""Pobiera wszystkie akty z Dziennika Ustaw przez API ELI Sejmu."""
import json, os, sys, time, urllib.request

API = "https://api.sejm.gov.pl/eli/acts/DU"
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "raw_du")

def fetch(url, retries=4):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "IV-RP-konstytucja/0.1"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            if i == retries - 1:
                raise
            time.sleep(2 * (i + 1))

def main():
    os.makedirs(OUT, exist_ok=True)
    years = fetch("https://api.sejm.gov.pl/eli/acts")
    du = next(p for p in years if p["code"] == "DU")
    for y in du["years"]:
        path = os.path.join(OUT, f"{y}.json")
        if os.path.exists(path):
            continue
        data = fetch(f"{API}/{y}")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        print(f"{y}: {data.get('count', 0)}", flush=True)
        time.sleep(0.15)

if __name__ == "__main__":
    main()
