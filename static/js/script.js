const menuToggle = document.querySelector("#menu-toggle");
const navigation = document.querySelector("#site-nav");

if (menuToggle && navigation) {
    menuToggle.hidden = false;
    menuToggle.addEventListener("click", () => {
        const isOpen = navigation.classList.toggle("open");
        menuToggle.setAttribute("aria-expanded", String(isOpen));
    });
}

const tourSearch = document.querySelector("#tour-search");
const priceFilter = document.querySelector("#price-filter");
const noMatches = document.querySelector("#no-matches");

if (tourSearch && priceFilter && noMatches) {
    const cards = document.querySelectorAll(".tour-card");

    function filterTours() {
        const query = tourSearch.value.trim().toLowerCase();
        const maxPrice = priceFilter.value === "" ? Infinity : Number(priceFilter.value);
        let found = false;

        for (const card of cards) {
            const matches = card.dataset.title.toLowerCase().includes(query)
                && Number(card.dataset.price) <= maxPrice;
            card.hidden = !matches;
            found ||= matches;
        }
        noMatches.hidden = found;
    }

    tourSearch.addEventListener("input", filterTours);
    priceFilter.addEventListener("input", filterTours);
    filterTours();
}

const tourForm = document.querySelector("#tour-form");
const formError = document.querySelector("#form-error");

if (tourForm && formError) {
    tourForm.noValidate = true;
    tourForm.addEventListener("submit", (event) => {
        const title = tourForm.elements.namedItem("title");
        const price = tourForm.elements.namedItem("price");
        let message = "";
        let invalidField;

        if (!title.value.trim() || !title.validity.valid) {
            message = "Введіть назву туру завдовжки до 120 символів.";
            invalidField = title;
        } else if (!price.validity.valid || !Number.isFinite(price.valueAsNumber)) {
            message = "Введіть ціну від 0,01 грн, максимум два знаки після коми.";
            invalidField = price;
        }

        formError.textContent = message;
        formError.hidden = !message;
        if (invalidField) {
            event.preventDefault();
            invalidField.focus();
        }
    });
}

const lightbox = document.querySelector("#lightbox");

if (lightbox) {
    const image = lightbox.querySelector("img");
    const closeButton = lightbox.querySelector("button");

    for (const link of document.querySelectorAll(".gallery-photo")) {
        link.addEventListener("click", (event) => {
            event.preventDefault();
            const thumbnail = link.querySelector("img");
            image.src = thumbnail.currentSrc || link.href;
            image.alt = thumbnail.alt;
            lightbox.showModal();
        });
    }
    lightbox.addEventListener("click", (event) => {
        if (event.target === lightbox || event.target === closeButton) {
            lightbox.close();
        }
    });
}
