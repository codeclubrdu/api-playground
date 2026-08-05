# API Playground — Python

Fetch data from your chosen API and display it in the console. Everything happens in `main.py` — a working `fetch_json` helper is given, the steps are comments.

Run it (from this folder, in the Codespace terminal or your own):

```
python3 main.py
```

### Step 1: See raw data

Fetch your API's example URL and print what comes back, unformatted. You're answering one question: **what shape is this?** (dict? list? how deep?)

Useful references:

- [Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) — API responses are dicts and lists all the way down
- [print()](https://docs.python.org/3/library/functions.html#print)

### Step 2: A report, not a dump

Pull out the 2-3 interesting fields and print them with labels.

Useful references:

- [f-strings](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
- [String methods](https://docs.python.org/3/library/stdtypes.html#string-methods) — `.split()`, `.title()`, `.strip()` for cleaning up fields

### Step 3: Make it interactive

Ask the user for something with `input()`, build the URL from their answer, fetch, display, loop until they quit. Now it's a program.

Useful references:

- [input()](https://docs.python.org/3/library/functions.html#input)
- [while loops](https://docs.python.org/3/reference/compound_stmts.html#while)
- [Errors and exceptions](https://docs.python.org/3/tutorial/errors.html#handling-exceptions) — for when the user types a pokémon that doesn't exist

### Step 4: Go further

- Second API: mash two together (weather for a city the user types → geocoding + forecast)
- Cache responses to a file so repeat lookups are instant
- Anything from the Ideas list in the main README
