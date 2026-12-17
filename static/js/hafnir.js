document.addEventListener("DOMContentLoaded", function () {

    const link = document.getElementById("hofn-link");
    const modal = document.getElementById("hofnModal");
    const closeBtn = document.querySelector(".hofn-close");

    if (!link || !modal || !closeBtn) return;

    link.addEventListener("click", function (e) {
        e.preventDefault();
        modal.style.display = "block";
    });

    closeBtn.addEventListener("click", function () {
        modal.style.display = "none";
    });

    modal.addEventListener("click", function (e) {
        if (e.target === modal) {
            modal.style.display = "none";
        }
    });

    document.addEventListener("keydown", function (e) {
        if (e.key === "Escape") {
            modal.style.display = "none";
        }
    });

});