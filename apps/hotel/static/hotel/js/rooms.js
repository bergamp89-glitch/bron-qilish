document.addEventListener("DOMContentLoaded", () => {
    const openButtons = document.querySelectorAll(".open-room-modal");
    const closeButtons = document.querySelectorAll(".close-room-modal");

    openButtons.forEach((button) => {
        button.addEventListener("click", () => {
            const modalId = button.getAttribute("data-modal");
            const modal = document.getElementById(modalId);

            if (modal) {
                modal.classList.add("active");
                document.body.style.overflow = "hidden";
            }
        });
    });

    closeButtons.forEach((button) => {
        button.addEventListener("click", () => {
            const modalId = button.getAttribute("data-modal");
            const modal = document.getElementById(modalId);

            if (modal) {
                modal.classList.remove("active");
                document.body.style.overflow = "";
            }
        });
    });

    document.addEventListener("keydown", (e) => {
        if (e.key === "Escape") {
            document.querySelectorAll(".room-modal.active").forEach((modal) => {
                modal.classList.remove("active");
            });
            document.body.style.overflow = "";
        }
    });

    const sliders = document.querySelectorAll("[data-room-slider]");

    sliders.forEach((slider) => {
        const images = slider.querySelectorAll("[data-slider-image]");
        const thumbs = slider.querySelectorAll("[data-slider-thumb]");
        const prevBtn = slider.querySelector("[data-slider-prev]");
        const nextBtn = slider.querySelector("[data-slider-next]");

        let currentIndex = 0;

        function showSlide(index) {
            if (!images.length) return;

            if (index < 0) index = images.length - 1;
            if (index >= images.length) index = 0;

            images.forEach((img, i) => {
                img.classList.toggle("active", i === index);
            });

            thumbs.forEach((thumb, i) => {
                thumb.classList.toggle("active", i === index);
            });

            currentIndex = index;
        }

        thumbs.forEach((thumb, index) => {
            thumb.addEventListener("click", () => showSlide(index));
        });

        if (prevBtn) {
            prevBtn.addEventListener("click", () => showSlide(currentIndex - 1));
        }

        if (nextBtn) {
            nextBtn.addEventListener("click", () => showSlide(currentIndex + 1));
        }

        showSlide(0);
    });

    const roomCards = document.querySelectorAll("[data-room-card]");

    roomCards.forEach((card) => {
        const mainImage = card.querySelector("[data-card-main]");
        const thumbs = card.querySelectorAll("[data-card-thumb]");

        thumbs.forEach((thumb) => {
            thumb.addEventListener("click", () => {
                const newSrc = thumb.getAttribute("src");

                if (mainImage && newSrc) {
                    mainImage.setAttribute("src", newSrc);
                }

                thumbs.forEach((item) => item.classList.remove("active"));
                thumb.classList.add("active");
            });
        });
    });
});