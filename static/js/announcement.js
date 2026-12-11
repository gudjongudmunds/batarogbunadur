document.addEventListener("DOMContentLoaded", function () {

    const box = document.getElementById("announcement-box");

    if (!box) return;

    const announcementId = box.dataset.announcementId;
    const storageKey = "announcement_closed_" + announcementId;

    if (localStorage.getItem(storageKey) === "true") {
        box.style.display = "none";
    }

    const closeBtn = document.getElementById(
        "close-announcement"
    );

    if (closeBtn) {
        closeBtn.addEventListener("click", function () {

            box.style.display = "none";

            localStorage.setItem(
                storageKey,
                "true"
            );

        });
    }

});