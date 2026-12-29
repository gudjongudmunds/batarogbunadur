document.addEventListener("DOMContentLoaded", function () {

    if (localStorage.getItem("feedbackShown")) {
        return;
    }

    let rating = 0;

    // Show popup after 15 seconds
    setTimeout(function () {
        const modal = document.getElementById("feedback-modal");
        if (modal) {
            modal.style.display = "flex";
        }
    }, 15000);

    // Star selection
    document.querySelectorAll(".stars span").forEach(star => {
        star.addEventListener("click", function () {

            rating = parseInt(this.dataset.value);

            document.querySelectorAll(".stars span").forEach((s, idx) => {
                s.classList.toggle("selected", idx < rating);
            });
        });
    });

    // Send feedback
    const sendButton = document.getElementById("send-feedback");

    if (sendButton) {
        sendButton.addEventListener("click", function () {

            fetch("/vista-umsogn/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/x-www-form-urlencoded",
                    "X-CSRFToken": getCookie("csrftoken")
                },
                body:
                    "einkunn=" + rating +
                    "&athugasemd=" +
                    encodeURIComponent(
                        document.getElementById("feedback-comment").value
                    )
            })
            .then(response => response.json())
            .then(data => {

                document.getElementById("feedback-modal").style.display = "none";

                localStorage.setItem(
                    "feedbackShown",
                    "true"
                );
            })
            .catch(error => {
                console.error("Villa:", error);
            });

        });
    }

    // Close popup
    const closeButton =
        document.getElementById("close-feedback");

    if (closeButton) {
        closeButton.addEventListener("click", function () {

            document.getElementById("feedback-modal")
                .style.display = "none";

            localStorage.setItem(
                "feedbackShown",
                "true"
            );

        });
    }

    /* ---------------------------
       Draggable popup
    --------------------------- */

    const modalContent =
        document.querySelector('.feedback-content');

    if (modalContent) {

        let isDragging = false;
        let offsetX = 0;
        let offsetY = 0;

        modalContent.addEventListener('mousedown', function (e) {
            if (window.innerWidth <= 768) {
            return;
            }

            if (
                e.target.tagName === "TEXTAREA" ||
                e.target.tagName === "INPUT" ||
                e.target.tagName === "BUTTON"
            ) {
                return;
            }

            isDragging = true;

            const rect =
                modalContent.getBoundingClientRect();

            offsetX = e.clientX - rect.left;
            offsetY = e.clientY - rect.top;

            modalContent.style.position = "fixed";
            modalContent.style.margin = "0";
            modalContent.style.cursor = "grabbing";
        });

        document.addEventListener('mousemove', function (e) {

            if (!isDragging) return;

            modalContent.style.left =
                (e.clientX - offsetX) + "px";

            modalContent.style.top =
                (e.clientY - offsetY) + "px";
        });

        document.addEventListener('mouseup', function () {

            isDragging = false;

            modalContent.style.cursor = "move";

        });
    }

});

function getCookie(name) {

    let cookieValue = null;

    document.cookie.split(';').forEach(cookie => {

        cookie = cookie.trim();

        if (cookie.startsWith(name + '=')) {

            cookieValue =
                decodeURIComponent(
                    cookie.substring(name.length + 1)
                );
        }
    });

    return cookieValue;
}