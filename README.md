# API Playground

Code Club RDU in-meeting project — fetch data from a real public API and display it.

## Folders

- `javascript/` — renders in-browser. The HTML and CSS are provided; `index.js` already grabs the output element. Fetch your API and render the result into the page. Open `index.html` in a browser to run it.
- `python/` — renders in the console. `main.py` has a working `fetch_json` helper; build it up step by step: see raw data, shape it into a report, make it interactive.

Each folder's README has step-by-step guidance with links to the right docs.

## No-setup option: GitHub Codespaces

We all work in this one repo, on branches — like a real team:

1. Get write access: drop your GitHub username in the Discord and a lead will add you as a collaborator
2. Green **Code** button → **Codespaces** tab → **Create codespace on main** (~30s to load)
3. First thing, make your team's branch: `git switch -c your-team-name` in the terminal
4. Commit + push from the Source Control panel as you go; open a Pull Request when you want eyes on your work

## Pick an API

Feel free to integrate with any API, below are some suggestions for no account needed, well vetted APIs you can get started with:

- **[Dog CEO](https://dog.ceo/dog-api/)** — random dog pictures. The easiest start: flat JSON, instant payoff.
  Try: <https://dog.ceo/api/breeds/image/random>
- **[PokéAPI](https://pokeapi.co)** — everything Pokémon: stats, types, sprites. Responses are big — pick out the fields you need.
  Try: <https://pokeapi.co/api/v2/pokemon/pikachu>
- **[Deck of Cards](https://deckofcardsapi.com)** — shuffle a real deck, draw cards, deal piles. The deck lives on the server, so two people can share one deck and build a card game.
  Try: <https://deckofcardsapi.com/api/deck/new/shuffle/?deck_count=1>
- **[Open-Meteo](https://open-meteo.com)** — weather forecasts. The classic weather app. Takes latitude/longitude (Raleigh is 35.78, -78.64); their [geocoding API](https://geocoding-api.open-meteo.com/v1/search?name=Raleigh) turns city names into coordinates.
  Try: <https://api.open-meteo.com/v1/forecast?latitude=35.78&longitude=-78.64&current_weather=true>
- **[Rick and Morty API](https://rickandmortyapi.com)** — characters, episodes, locations, with search filters and paging built in.
  Try: <https://rickandmortyapi.com/api/character/?name=rick&status=alive>

Want something else? Check out [public-apis](https://github.com/public-apis/public-apis).

## Some "Go further" Ideas

- Slideshow of dog pictures with a "next dog" button
- Weather dashboard for your city
- Higher-or-lower card game against the deck
- Pokémon comparer: two names in, stat winner out

## Unsolicited tips

- Print/log the raw JSON once first — knowing the shape of the data is half the work
- Rotate the keyboard every so often (driver/navigator)
- Stuck on setup? Ask for help!
