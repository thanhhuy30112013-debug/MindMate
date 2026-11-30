document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("librarySearch");

    const filterButtons =
        document.querySelectorAll(".library-category-btn");

    const bookCards =
        document.querySelectorAll(".book-card");


    // Nếu không phải trang Library thì không làm gì
    if (!searchInput || bookCards.length === 0) {
        return;
    }


    let currentCategory = "all";


    function filterBooks() {

        const searchValue =
            searchInput.value.toLowerCase().trim();


        bookCards.forEach(function (card) {

            const category =
                card.dataset.category;

            const content =
                card.textContent.toLowerCase();


            const matchesCategory =
                currentCategory === "all" ||
                category === currentCategory;


            const matchesSearch =
                content.includes(searchValue);


            if (matchesCategory && matchesSearch) {

                card.style.display = "";

            } else {

                card.style.display = "none";

            }

        });

    }


    // ==========================
    // CATEGORY BUTTONS
    // ==========================

    filterButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            filterButtons.forEach(function (btn) {
                btn.classList.remove("active");
            });


            button.classList.add("active");


            currentCategory =
                button.dataset.category;


            filterBooks();

        });

    });


    // ==========================
    // SEARCH
    // ==========================

    searchInput.addEventListener("input", function () {

        filterBooks();

    });


    // ==========================
    // "XEM TẤT CẢ"
    // ==========================

    const categoryViewButtons =
        document.querySelectorAll(".category-view-btn");


    categoryViewButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const category =
                button.dataset.category;


            currentCategory = category;


            filterButtons.forEach(function (btn) {

                btn.classList.remove("active");


                if (btn.dataset.category === category) {

                    btn.classList.add("active");

                }

            });


            filterBooks();


            window.scrollTo({
                top: 0,
                behavior: "smooth"
            });

        });

    });

});