# API Playground — JavaScript

Fetch data from your chosen API and render it into the page. The HTML and CSS are done; everything happens in `index.js`. Open `index.html` in a browser to run it (or serve it from a Codespace: `python3 -m http.server` and open the forwarded port).

### Step 1: Fetch and log

Fetch your API's example URL, log the result, and study its shape in the browser console (F12).

Useful references:

- [fetch()](https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch)
- [Using promises / async-await](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
- [console.log()](https://developer.mozilla.org/en-US/docs/Web/API/console/log_static)
- [Working with JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON)

### Step 2: Put it on the page

Pull out the fields you care about and render them into the `#output` div — text, an image, a list.

Useful references:

- [Document.createElement()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createElement)
- [Element.replaceChildren()](https://developer.mozilla.org/en-US/docs/Web/API/Element/replaceChildren)
- [textContent](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent)
- [HTMLImageElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/src)

### Step 3: Make it interactive

Add a button ("next dog!") or an input (a city, a pokémon name) that triggers a fresh fetch.

Useful references:

- [addEventListener()](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener)
- [HTMLInputElement value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement)
- [Template literals](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals) — for building URLs from input

### Step 4: Go further

- Loading state while the fetch is in flight
- Handle the sad path: what does your API return for a typo?
- Second API, or any of the Ideas in the main README
