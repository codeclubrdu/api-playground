# API Playground — pick an API from the main README, fetch it, display it.
# Run: python3 main.py

import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen


# Given: downloads a URL and returns the parsed JSON
# (some APIs reject Python's default user-agent, hence the header)
def fetch_json(url):
    req = Request(url, headers={"User-Agent": "code-club-rdu"})
    with urlopen(req) as res:
        return json.load(res)


# Pattern: one function, one job — fetching and displaying stay separate.


# STEP 1: fetch your API's example URL and return the result, e.g.
#   return fetch_json("https://dog.ceo/api/breeds/image/random")
def fetch_data():
    pass  # TODO


# STEP 2: pull out 2-3 fields and print them with labels
#   print(f"Breed: {breed}")
def display(data):
    pass  # TODO


# STEP 3: loop — input(), build the URL from the answer, fetch, display.
# Blank answer quits. Bad input? try/except HTTPError.
def main():
    print("Pick an API and fetch something!")
    # TODO


if __name__ == "__main__":
    main()


# STEP 4: go further — second API, cache to a file, or the README Ideas list
