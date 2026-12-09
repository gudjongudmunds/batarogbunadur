document.addEventListener("DOMContentLoaded", function () {

    if (localStorage.getItem("feedbackShown")) {
        return;
    }

    let rating = 0;

    setTimeout(function () {

        document.getElementById(
            "feedback-modal"
        ).style.display = "block";

    }, 30000);

    document.querySelectorAll(".stars span")
        .forEach(star => {

            star.addEventListener("click", function() {

                rating = this.dataset.value;

                document.querySelectorAll(".stars span")
                    .forEach((s, idx) => {

                        s.classList.toggle(
                            "selected",
                            idx < rating
                        );

                    });

            });

        });

    document.getElementById("send-feedback")
        .addEventListener("click", function() {

            fetch("/vista-umsogn/", {
                method: "POST",
                headers: {
                    "Content-Type":
                    "application/x-www-form-urlencoded",
                    "X-CSRFToken":
                    getCookie("csrftoken")
                },
                body:
                "einkunn=" + rating +
                "&athugasemd=" +
                encodeURIComponent(
                    document.getElementById(
                        "feedback-comment"
                    ).value
                )
            })
            .then(r => r.json())
            .then(() => {

                document.getElementById(
                    "feedback-modal"
                ).style.display = "none";

                localStorage.setItem(
                    "feedbackShown",
                    "true"
                );

            });

        });

});


function getCookie(name) {

    let cookieValue = null;

    document.cookie.split(';').forEach(cookie => {

        cookie = cookie.trim();

        if (
            cookie.startsWith(
                name + '='
            )
        ) {
            cookieValue =
            decodeURIComponent(
                cookie.substring(
                    name.length + 1
                )
            );
        }

    });

    return cookieValue;
}