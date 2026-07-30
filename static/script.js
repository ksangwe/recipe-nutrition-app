// Grab references to the page elements we need.
const queryInput = document.getElementById("query");
const dietSelect = document.getElementById("diet");
const maxCaloriesInput = document.getElementById("maxCalories");
const sortSelect = document.getElementById("sort");
const searchBtn = document.getElementById("searchBtn");
const statusEl = document.getElementById("status");
const resultsEl = document.getElementById("results");

// Run a search when the button is clicked or Enter is pressed in the search box.
searchBtn.addEventListener("click", runSearch);
queryInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") runSearch();
});

async function runSearch() {
    const query = queryInput.value.trim();

    if (!query) {
        showStatus("Please enter a search term.", true);
        return;
    }

    // Build the query string for our own backend (not Spoonacular directly).
    const params = new URLSearchParams({ q: query });
    if (dietSelect.value) params.append("diet", dietSelect.value);
    if (maxCaloriesInput.value) params.append("maxCalories", maxCaloriesInput.value);
    if (sortSelect.value) params.append("sort", sortSelect.value);

    setLoading(true);
    showStatus("Searching recipes...");
    resultsEl.innerHTML = "";

    try {
        const response = await fetch(`/api/search?${params.toString()}`);
        const data = await response.json();

        if (!response.ok) {
            // The backend sends a friendly error message in data.error.
            showStatus(data.error || "Something went wrong.", true);
            return;
        }

        if (!data.results || data.results.length === 0) {
            showStatus("No recipes found. Try a different search.", false);
            return;
        }

        showStatus(`Found ${data.results.length} recipes.`);
        renderResults(data.results);
    } catch (err) {
        // Network error or the server is unreachable.
        showStatus("Could not connect to the server. Please try again.", true);
    } finally {
        setLoading(false);
    }
}

function renderResults(recipes) {
    resultsEl.innerHTML = recipes.map(cardHtml).join("");
}

// Build the HTML for a single recipe card.
function cardHtml(recipe) {
    const image = recipe.image || "";
    const time = recipe.readyInMinutes ? `${recipe.readyInMinutes} min` : "—";
    const servings = recipe.servings ? `${recipe.servings} servings` : "—";

    return `
        <article class="card">
            <img src="${image}" alt="${escapeHtml(recipe.title)}"
                 onerror="this.style.visibility='hidden'">
            <div class="card-body">
                <h3>${escapeHtml(recipe.title)}</h3>
                <div class="meta">
                    <span>⏱ ${time}</span>
                    <span>🍽 ${servings}</span>
                </div>
                <div class="nutrition">
                    <span>${recipe.calories || "—"}</span>
                    <span>${recipe.protein || "—"} protein</span>
                    <span>${recipe.carbs || "—"} carbs</span>
                    <span>${recipe.fat || "—"} fat</span>
                </div>
            </div>
        </article>
    `;
}

function setLoading(isLoading) {
    searchBtn.disabled = isLoading;
    searchBtn.textContent = isLoading ? "Searching..." : "Search";
}

function showStatus(message, isError = false) {
    statusEl.textContent = message;
    statusEl.classList.toggle("error", isError);
}

// Prevent recipe titles from breaking the HTML (basic XSS safety).
function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text ?? "";
    return div.innerHTML;
}