document.addEventListener("DOMContentLoaded", () => {
    const navToggle = document.getElementById("navToggle");
    const navMenu = document.getElementById("navMenu");

    if (navToggle && navMenu) {
        navToggle.addEventListener("click", () => {
            navToggle.classList.toggle("active");
            navMenu.classList.toggle("active");
        });

        navMenu.querySelectorAll("a").forEach((link) => {
            link.addEventListener("click", () => {
                navToggle.classList.remove("active");
                navMenu.classList.remove("active");
            });
        });
    }

    const testimonialTrack = document.getElementById("testimonialTrack");
    const prevBtn = document.getElementById("testimonialPrev");
    const nextBtn = document.getElementById("testimonialNext");

    if (testimonialTrack && prevBtn && nextBtn) {
        const cards = testimonialTrack.children;
        let index = 0;

        function updateSlider() {
            const isMobile = window.innerWidth <= 720;
            const isTablet = window.innerWidth <= 1100;

            if (isMobile) {
                testimonialTrack.style.transform = `translateX(-${index * 100}%)`;
                testimonialTrack.style.gridTemplateColumns = `repeat(${cards.length}, 100%)`;
            } else if (isTablet) {
                testimonialTrack.style.transform = `translateX(-${index * 50}%)`;
                testimonialTrack.style.gridTemplateColumns = `repeat(${cards.length}, 50%)`;
            } else {
                testimonialTrack.style.transform = "translateX(0)";
                testimonialTrack.style.gridTemplateColumns = "repeat(3, 1fr)";
                index = 0;
            }
        }

        nextBtn.addEventListener("click", () => {
            if (window.innerWidth > 1100) return;
            const maxIndex = window.innerWidth <= 720 ? cards.length - 1 : cards.length - 2;
            index = index >= maxIndex ? 0 : index + 1;
            updateSlider();
        });

        prevBtn.addEventListener("click", () => {
            if (window.innerWidth > 1100) return;
            const maxIndex = window.innerWidth <= 720 ? cards.length - 1 : cards.length - 2;
            index = index <= 0 ? maxIndex : index - 1;
            updateSlider();
        });

        window.addEventListener("resize", updateSlider);
        updateSlider();
    }

    const faqItems = document.querySelectorAll(".faq-item");

    faqItems.forEach((item) => {
        const button = item.querySelector(".faq-question");
        const answer = item.querySelector(".faq-answer");

        if (item.classList.contains("active") && answer) {
            answer.style.maxHeight = answer.scrollHeight + "px";
        }

        if (button) {
            button.addEventListener("click", () => {
                const isActive = item.classList.contains("active");

                faqItems.forEach((faq) => {
                    faq.classList.remove("active");
                    const faqAnswer = faq.querySelector(".faq-answer");
                    if (faqAnswer) {
                        faqAnswer.style.maxHeight = null;
                    }
                });

                if (!isActive) {
                    item.classList.add("active");
                    if (answer) {
                        answer.style.maxHeight = answer.scrollHeight + "px";
                    }
                }
            });
        }
    });
});