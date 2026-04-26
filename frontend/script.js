// ===== GLOBAL VARIABLES =====
let allReviews = [];

// ===== ANALYZE REVIEWS =====
async function analyzeReviews() {
    const url = document.getElementById("productUrl").value.trim();

    // URL Check
    if (!url) {
        showAlert("Please paste a product URL first!");
        return;
    }

    // Valid URL Check
    if (!isValidUrl(url)) {
        showAlert("Please enter a valid Amazon, Flipkart or Meesho URL!");
        return;
    }

    // Show Loader
    toggleLoader(true);

    try {
        // API Call
        const response = await fetch("http://localhost:5000/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();

        // Error Check
        if (data.error) {
            showAlert(data.error);
            toggleLoader(false);
            return;
        }

        // Store Reviews
        allReviews = data.reviews;

        // Show Results
        displayResults(data);

    } catch (error) {
        showAlert("Server not connected! Please start backend first.");
    }

    // Hide Loader
    toggleLoader(false);
}


// ===== DISPLAY RESULTS =====
function displayResults(data) {
    // Show Result Section
    const resultSection = document.getElementById("resultSection");
    resultSection.classList.remove("hidden");

    // Scroll to Results
    resultSection.scrollIntoView({ behavior: "smooth" });

    // Update Trust Score
    updateTrustScore(data.trust_score);

    // Update Mini Stats
    document.getElementById("realCount").textContent = data.real_count;
    document.getElementById("fakeCount").textContent = data.fake_count;
    document.getElementById("totalCount").textContent = data.total_reviews;

    // Update Donut Chart
    updateDonutChart(data.fake_percent, data.real_percent);

    // Update Fake Percent
    document.getElementById("fakePercent").textContent = data.fake_percent + "%";

    // Render Reviews
    renderReviews(data.reviews);
}


// ===== UPDATE TRUST SCORE =====
function updateTrustScore(score) {
    // Animate Score
    const scoreEl = document.getElementById("trustScore");
    animateNumber(scoreEl, 0, score, 1000);

    // Trust Level
    const levelEl = document.getElementById("trustLevel");
    if (score >= 8) {
        levelEl.textContent = "✅ Very Trustworthy";
        levelEl.style.color = "#10B981";
    } else if (score >= 6) {
        levelEl.textContent = "🟡 Moderate Trust";
        levelEl.style.color = "#F59E0B";
    } else if (score >= 4) {
        levelEl.textContent = "🟠 Risky Product";
        levelEl.style.color = "#F97316";
    } else {
        levelEl.textContent = "🔴 Danger - Avoid!";
        levelEl.style.color = "#EF4444";
    }
}


// ===== UPDATE DONUT CHART =====
function updateDonutChart(fakePercent, realPercent) {
    const circumference = 251.2;

    const realDash = (realPercent / 100) * circumference;
    const fakeDash = (fakePercent / 100) * circumference;

    const donutReal = document.getElementById("donutReal");
    const donutFake = document.getElementById("donutFake");

    // Real Arc
    donutReal.style.strokeDasharray = `${realDash} ${circumference}`;
    donutReal.style.strokeDashoffset = "0";

    // Fake Arc - starts after real
    donutFake.style.strokeDasharray = `${fakeDash} ${circumference}`;
    donutFake.style.strokeDashoffset = `-${realDash}`;
}


// ===== RENDER REVIEWS =====
function renderReviews(reviews) {
    const list = document.getElementById("reviewsList");
    list.innerHTML = "";

    if (reviews.length === 0) {
        list.innerHTML = `
            <div style="text-align:center; padding:40px; color:#6B7280;">
                <i class="fa-solid fa-inbox" style="font-size:40px; margin-bottom:12px;"></i>
                <p>No reviews found!</p>
            </div>
        `;
        return;
    }

    reviews.forEach((review, index) => {
        const isFake = review.label.includes("FAKE");
        const card = document.createElement("div");
        card.className = `review-card ${isFake ? "fake" : "real"}`;
        card.setAttribute("data-type", isFake ? "fake" : "real");

        // Star Rating
        const stars = generateStars(review.rating);

        // Reason Tags
        const reasonTags = review.reasons.map(r =>
            `<span class="reason-tag">${r}</span>`
        ).join("");

        // Avatar Letter
        const avatarLetter = review.name.charAt(0).toUpperCase();

        card.innerHTML = `
            <div class="review-top">
                <div class="reviewer-info">
                    <div class="reviewer-avatar">${avatarLetter}</div>
                    <div>
                        <div class="reviewer-name">${review.name}</div>
                        <div class="reviewer-source">${review.source}</div>
                    </div>
                </div>
                <div class="review-label ${isFake ? "fake" : "real"}">
                    ${review.label}
                </div>
            </div>

            <p class="review-text">${review.text}</p>

            <div class="review-footer">
                <div class="review-rating">${stars} ${review.rating}/5</div>
                <div class="review-reasons">${reasonTags}</div>
            </div>
        `;

        // Animate Card In
        card.style.opacity = "0";
        card.style.transform = "translateY(20px)";
        list.appendChild(card);

        setTimeout(() => {
            card.style.transition = "all 0.4s ease";
            card.style.opacity = "1";
            card.style.transform = "translateY(0)";
        }, index * 80);
    });
}


// ===== FILTER REVIEWS =====
function filterReviews(type) {
    // Update Active Tab
    document.querySelectorAll(".tab").forEach(tab => {
        tab.classList.remove("active");
    });
    event.target.classList.add("active");

    // Filter Cards
    const cards = document.querySelectorAll(".review-card");
    cards.forEach(card => {
        if (type === "all") {
            card.style.display = "block";
        } else {
            if (card.getAttribute("data-type") === type) {
                card.style.display = "block";
            } else {
                card.style.display = "none";
            }
        }
    });
}


// ===== HELPER FUNCTIONS =====

// Generate Stars
function generateStars(rating) {
    let stars = "";
    for (let i = 1; i <= 5; i++) {
        if (i <= rating) {
            stars += "⭐";
        }
    }
    return stars;
}

// Animate Number
function animateNumber(element, start, end, duration) {
    let startTime = null;
    function step(timestamp) {
        if (!startTime) startTime = timestamp;
        const progress = Math.min((timestamp - startTime) / duration, 1);
        element.textContent = (progress * (end - start) + start).toFixed(1);
        if (progress < 1) {
            requestAnimationFrame(step);
        }
    }
    requestAnimationFrame(step);
}

// Toggle Loader
function toggleLoader(show) {
    document.getElementById("btnText").classList.toggle("hidden", show);
    document.getElementById("btnLoader").classList.toggle("hidden", !show);
}

// Show Alert
function showAlert(message) {
    // Remove Old Alert
    const oldAlert = document.querySelector(".custom-alert");
    if (oldAlert) oldAlert.remove();

    // Create Alert
    const alert = document.createElement("div");
    alert.className = "custom-alert";
    alert.style.cssText = `
        position: fixed;
        top: 90px;
        right: 20px;
        background: #1E1E2E;
        border: 1px solid #EF4444;
        color: #EF4444;
        padding: 14px 20px;
        border-radius: 12px;
        font-size: 14px;
        font-weight: 500;
        z-index: 9999;
        animation: slideIn 0.3s ease;
        max-width: 300px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    `;
    alert.innerHTML = `⚠️ ${message}`;
    document.body.appendChild(alert);

    // Auto Remove
    setTimeout(() => alert.remove(), 3000);
}

// Valid URL Check
function isValidUrl(url) {
    return url.includes("amazon") ||
           url.includes("flipkart") ||
           url.includes("meesho");
}

// Enter Key Support
document.getElementById("productUrl").addEventListener("keypress", function(e) {
    if (e.key === "Enter") {
        analyzeReviews();
    }
});