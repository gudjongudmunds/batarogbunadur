document.addEventListener('DOMContentLoaded', () => { 
    const rows = document.querySelectorAll('.clickable-row'); 
    rows.forEach(row => { 
        row.addEventListener('click', () => { 
            window.location.href = row.dataset.href; 
        });
     });
 }); 
 

 function goBack() {
    window.history.back();
}
function goForward() {
    window.history.forward();
}


document.addEventListener('DOMContentLoaded', function() {
    var rows = document.querySelectorAll('.newest-items-table .clickable-row');
    rows.forEach(function(row) {
        row.addEventListener('click', function() {
            window.location = this.querySelector('a.table-link').href;
        });
    });
});

document.addEventListener('DOMContentLoaded', function () {

    const uploads = document.querySelectorAll('.image-upload');

    if (!uploads.length) {
        return;
    }

    uploads.forEach((field, index) => {

        const wrapper = field.closest('p');

        if (index > 0 && wrapper) {
            wrapper.style.display = 'none';
        }

        field.addEventListener('change', function () {

            if (field.files.length > 0) {

                const nextField = uploads[index + 1];

                if (nextField) {

                    const nextWrapper =
                        nextField.closest('p');

                    if (nextWrapper) {
                        nextWrapper.style.display = 'block';
                    }

                }

            }

        });

    });

});

document.addEventListener("DOMContentLoaded", function () {

    const mainImage =
        document.getElementById("currentImage");

    const thumbs =
        document.querySelectorAll(".gallery-thumbs img");

    const counter =
        document.getElementById("imageCounter");

    let currentIndex = 0;

    const images =
        Array.from(thumbs).map(img => img.src);

    function updateImage(index) {

        currentIndex = index;

        mainImage.src = images[index];

        if (counter) {
            counter.textContent =
                (index + 1) + " / " + images.length;
        }
    }

    thumbs.forEach(function (thumb, index) {

        thumb.addEventListener("click", function () {

            updateImage(index);

        });

    });

    window.nextImage = function () {

        let next =
            (currentIndex + 1) % images.length;

        updateImage(next);

    };

    window.previousImage = function () {

        let prev =
            (currentIndex - 1 + images.length)
            % images.length;

        updateImage(prev);

    };

    mainImage.addEventListener("click", function () {

        nextImage();

    });

    updateImage(0);

});