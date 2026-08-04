# API Playground — pick an API from the README, fetch it, display the result
# Run: python3 main.py  (stdlib only, no pip installs)

import json
from urllib.request import Request, urlopen


# fetches a URL and returns the parsed JSON — this part is done for you
# (some APIs reject Python's default user-agent, hence the header)
def fetch_json(url):
    req = Request(url, headers={"User-Agent": "code-club-rdu"})
    with urlopen(req) as res:
        return json.load(res)


def main():
    print("Pick an API and fetch something!")

    # STEP 1: fetch a URL from your chosen API, e.g.
    #   data = fetch_json("https://dog.ceo/api/breeds/image/random")

    # STEP 2: print the raw data to see its shape
    #   print(data)

    # STEP 3: display it nicely — pull out the fields you care about,
    # format them, print a little report

    # STEP 4: make it yours — take input() from the user, loop for
    # repeat lookups, add a second API... see the Ideas list in the README


if __name__ == "__main__":
    main()
