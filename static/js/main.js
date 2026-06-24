console.log("MediConnect Loaded");document.addEventListener("DOMContentLoaded", () => {

    const searchInput =
        document.getElementById("doctorSearch");

    const applyBtn = document.getElementById("applyFilters");
    const resetBtn = document.getElementById("resetFilters");

    const specialityFilter =
        document.getElementById("specialityFilter");

    const ratingFilter =
        document.getElementById("ratingFilter");

    const doctorCards =
        document.querySelectorAll(".doctor-list-card");

    if (applyBtn) {

        applyBtn.addEventListener("click", () => {

            const speciality =
                specialityFilter.value;

            const rating =
                parseFloat(ratingFilter.value) || 0;

            doctorCards.forEach(card => {

                const cardSpeciality =
                    card.dataset.speciality;

                const cardRating =
                    parseFloat(card.dataset.rating);

                let visible = true;

                if (
                    speciality &&
                    cardSpeciality !== speciality
                ) {
                    visible = false;
                }

                if (
                    rating &&
                    cardRating < rating
                ) {
                    visible = false;
                }

                card.style.display =
                    visible ? "grid" : "none";

            });

        });

    }

    if (resetBtn) {

        resetBtn.addEventListener("click", () => {

            specialityFilter.value = "";
            ratingFilter.value = "";

            doctorCards.forEach(card => {
                card.style.display = "grid";
            });

        });

    }

    if (searchInput) {
        searchInput.addEventListener("keyup", () => {
            const searchTerm =
                searchInput.value.toLowerCase();
            doctorCards.forEach(card => {
                const text =
                    card.innerText.toLowerCase();
                if (text.includes(searchTerm)) {
                    card.style.display = "grid";
                } else {
                    card.style.display = "none";
                }
            });
        });
    }

});