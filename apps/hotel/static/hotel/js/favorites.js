document.addEventListener("DOMContentLoaded", () => {
    const favoriteButtons = document.querySelectorAll("[data-favorite-btn]");
    const favoriteKey = "hotel_favorites";

    const showAllRoomsBtn = document.getElementById("showAllRoomsBtn");
    const showFavoriteRoomsBtn = document.getElementById("showFavoriteRoomsBtn");
    const favoritesCount = document.getElementById("favoritesCount");
    const roomWrappers = document.querySelectorAll("[data-room-wrapper]");
    const favoritesEmptyState = document.getElementById("favoritesEmptyState");

    function getFavorites() {
        try {
            return JSON.parse(localStorage.getItem(favoriteKey)) || [];
        } catch {
            return [];
        }
    }

    function setFavorites(items) {
        localStorage.setItem(favoriteKey, JSON.stringify(items));
    }

    function updateFavoriteButtons() {
        const favorites = getFavorites();

        favoriteButtons.forEach((button) => {
            const roomId = button.getAttribute("data-room-id");
            const isFavorite = favorites.includes(roomId);

            button.classList.toggle("active", isFavorite);
            button.textContent = isFavorite ? "♥" : "♡";
        });
    }

    function updateFavoritesCount() {
        const favorites = getFavorites();
        if (favoritesCount) {
            favoritesCount.textContent = favorites.length;
        }
    }

    function showAllRooms() {
        roomWrappers.forEach((wrapper) => {
            wrapper.style.display = "";
        });

        if (favoritesEmptyState) {
            favoritesEmptyState.style.display = "none";
        }

        if (showAllRoomsBtn) showAllRoomsBtn.classList.add("active");
        if (showFavoriteRoomsBtn) showFavoriteRoomsBtn.classList.remove("active");
    }

    function showFavoriteRooms() {
        const favorites = getFavorites();
        let visibleCount = 0;

        roomWrappers.forEach((wrapper) => {
            const roomId = wrapper.getAttribute("data-room-id");

            if (favorites.includes(roomId)) {
                wrapper.style.display = "";
                visibleCount++;
            } else {
                wrapper.style.display = "none";
            }
        });

        if (favoritesEmptyState) {
            favoritesEmptyState.style.display = visibleCount === 0 ? "block" : "none";
        }

        if (showAllRoomsBtn) showAllRoomsBtn.classList.remove("active");
        if (showFavoriteRoomsBtn) showFavoriteRoomsBtn.classList.add("active");
    }

    if (showAllRoomsBtn) {
        showAllRoomsBtn.addEventListener("click", showAllRooms);
    }

    if (showFavoriteRoomsBtn) {
        showFavoriteRoomsBtn.addEventListener("click", showFavoriteRooms);
    }

    favoriteButtons.forEach((button) => {
        button.addEventListener("click", () => {
            const roomId = button.getAttribute("data-room-id");
            let favorites = getFavorites();

            if (favorites.includes(roomId)) {
                favorites = favorites.filter((id) => id !== roomId);
            } else {
                favorites.push(roomId);
            }

            setFavorites(favorites);
            updateFavoriteButtons();
            updateFavoritesCount();

            if (showFavoriteRoomsBtn && showFavoriteRoomsBtn.classList.contains("active")) {
                showFavoriteRooms();
            }
        });
    });

    updateFavoriteButtons();
    updateFavoritesCount();
});