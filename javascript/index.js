// API Playground — pick an API from the README, fetch it, display the result

// the div on the page where your results go
const output = document.getElementById("output");

async function main() {
	output.textContent = "Pick an API and fetch something!";

	// STEP 1: fetch a URL from your chosen API, e.g.
	//   const res = await fetch("https://dog.ceo/api/breeds/image/random");
	//   const data = await res.json();

	// STEP 2: log it to see the shape (open the browser console with F12)
	//   console.log(data);

	// STEP 3: display it — set output.textContent, or build elements:
	//   const img = document.createElement("img");
	//   img.src = data.message;
	//   output.replaceChildren(img);

	// STEP 4: make it yours — a button for the next fetch, an input to
	// search, nicer formatting... see the Ideas list in the README
}

main();
