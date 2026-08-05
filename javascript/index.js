// API Playground — pick an API from the main README, fetch it, display it.
// Run: open index.html in a browser

// the div on the page where your results go
const output = document.getElementById("output");

// Pattern: one function, one job — fetching and rendering stay separate.

// STEP 1: fetch your API's example URL and return the parsed JSON, e.g.
async function fetchData() {
	// TODO
}

// STEP 2: pull out 2-3 fields and put them on the page
function render(data) {
	// TODO
}

// STEP 3: wire it up — fetch, then render. console.log(data) first to
// see the shape. Then add a button or input that fetches again.
async function main() {
	output.textContent = "Pick an API and fetch something!";
	// TODO
}

main();

// STEP 4: go further — loading state, handle a bad fetch (res.ok),
// second API, or the README Ideas list
