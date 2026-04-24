const form = document.getElementById("recommendation-form");
const titleInput = document.getElementById("title");
const statusText = document.getElementById("status");
const resultsList = document.getElementById("results-list");

function renderStars(rating) {
    const filledStars = "&#9733;".repeat(rating);
    const emptyStars = "&#9734;".repeat(5 - rating);
    return `${filledStars}${emptyStars}`;
}

function showEmptyState(message) {
    resultsList.innerHTML = `<div class="empty-state">${message}</div>`;
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const title = titleInput.value.trim();
    resultsList.innerHTML = "";

    if (!title) {
        statusText.textContent = "Please enter a book title.";
        return;
    }

    statusText.textContent = "Looking for similar books...";

    try {
        const response = await fetch(`/api/recommend?title=${encodeURIComponent(title)}`);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong.");
        }

        statusText.textContent = `Showing recommendations for "${data.title}".`;

        if (!data.recommendations.length) {
            showEmptyState("No recommendations were returned for that title.");
            return;
        }

        data.recommendations.forEach((book) => {
            const card = document.createElement("article");
            card.className = "book-card";
            card.innerHTML = `
                <img class="book-cover" src="${book.image_url}" alt="Cover of ${book.title}">
                <div class="book-body">
                    <h3 class="book-title">${book.title}</h3>
                    <div class="book-meta">
                        <span class="rating-badge">${renderStars(book.rating)} ${book.rating}/5</span>
                    </div>
                    <p class="book-genre">${book.genre || "Genre unavailable"}</p>
                </div>
            `;
            resultsList.appendChild(card);
        });
    } catch (error) {
        statusText.textContent = error.message;
        showEmptyState("Try another title from your dataset.");
    }
});
