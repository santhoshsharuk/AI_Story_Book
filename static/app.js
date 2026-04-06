const keywordInput = document.getElementById("keyword");
const generateBtn = document.getElementById("generateBtn");
const resetBtn = document.getElementById("resetBtn");
const statusNode = document.getElementById("status");
const pagesNode = document.getElementById("pages");
const bookTitleNode = document.getElementById("bookTitle");
const bookMetaNode = document.getElementById("bookMeta");

const DEFAULT_EMPTY = `
  <div class="empty-state">
    <h3>Start with a keyword</h3>
    <p>Generate to see illustrated pages appear here.</p>
  </div>
`;

function setStatus(text, isError = false) {
  statusNode.textContent = text;
  statusNode.style.color = isError ? "#9f1239" : "#1f564f";
}

function setLoading(isLoading) {
  generateBtn.disabled = isLoading;
  generateBtn.textContent = isLoading ? "Generating..." : "Generate Story Book";
}

function renderPages(keyword, pages) {
  bookTitleNode.textContent = `Story Book: ${keyword}`;
  bookMetaNode.textContent = `${pages.length} illustrated scenes`;

  pagesNode.classList.remove("empty");
  pagesNode.innerHTML = pages
    .map(
      (page, idx) => `
      <article class="page-card" style="animation-delay:${idx * 80}ms">
        <img src="${page.image}" alt="Scene ${idx + 1}" loading="lazy" />
        <div class="page-body">
          <span class="badge">Scene ${idx + 1}</span>
          <p class="scene">${page.scene}</p>
        </div>
      </article>
    `,
    )
    .join("");
}

async function generateStory() {
  const keyword = keywordInput.value.trim();
  if (!keyword) {
    setStatus("Please enter a story prompt first.", true);
    keywordInput.focus();
    return;
  }

  setLoading(true);
  setStatus("Creating your storybook...");

  try {
    const response = await fetch("/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ keyword }),
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || "Failed to generate story");
    }

    renderPages(data.keyword, data.pages || []);
    setStatus("Story generated successfully.");
  } catch (err) {
    setStatus(err.message || "Something went wrong.", true);
  } finally {
    setLoading(false);
  }
}

function resetStudio() {
  keywordInput.value = "";
  bookTitleNode.textContent = "Your Story Book";
  bookMetaNode.textContent = "No story generated yet.";
  pagesNode.classList.add("empty");
  pagesNode.innerHTML = DEFAULT_EMPTY;
  setStatus("Ready to create.");
}

generateBtn.addEventListener("click", generateStory);
resetBtn.addEventListener("click", resetStudio);
keywordInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && (event.ctrlKey || event.metaKey)) {
    generateStory();
  }
});
