// ==========================================
// CLICKABLE TABLE ROWS
// ==========================================

document.addEventListener('DOMContentLoaded', () => {
    const rows = document.querySelectorAll('.clickable-row');

    rows.forEach(row => {
        row.addEventListener('click', () => {
            window.location.href = row.dataset.href;
        });
    });
});


// ==========================================
// BACK AND FORWARD BUTTONS
// ==========================================

function goBack() {
    window.history.back();
}

function goForward() {
    window.history.forward();
}


// ==========================================
// NEWEST ITEMS TABLE
// ==========================================

document.addEventListener('DOMContentLoaded', function () {
    const rows = document.querySelectorAll(
        '.newest-items-table .clickable-row'
    );

    rows.forEach(function (row) {
        row.addEventListener('click', function () {
            window.location = this.querySelector('a.table-link').href;
        });
    });
});


// ==========================================
// IMAGE UPLOAD VALIDATION
// ==========================================

document.addEventListener('DOMContentLoaded', function () {

    const uploads = document.querySelectorAll('.image-upload');

    if (!uploads.length) {
        return;
    }

    const MAX_SIZE = 5 * 1024 * 1024;

    const ALLOWED_TYPES = [
        'image/jpeg',
        'image/png',
        'image/webp'
    ];

    uploads.forEach((field, index) => {

        const wrapper = field.closest('p');

        // Hide all upload fields except the first
        if (index > 0 && wrapper) {
            wrapper.style.display = 'none';
        }

        field.addEventListener('change', function () {

            // Remove previous error
            const oldError = wrapper.querySelector('.image-error');

            if (oldError) {
                oldError.remove();
            }

            if (!field.files.length) {
                return;
            }

            const file = field.files[0];

            let errorMessage = '';

            // Check image size
            if (file.size > MAX_SIZE) {
                errorMessage =
                    'Myndin má ekki vera stærri en 5 MB.';
            }

            // Check image format
            else if (!ALLOWED_TYPES.includes(file.type)) {
                errorMessage =
                    'Aðeins JPG, PNG og WebP myndir eru leyfðar.';
            }

            // Show error immediately
            if (errorMessage) {

                const error = document.createElement('div');

                error.className = 'image-error';

                error.textContent = errorMessage;

                wrapper.appendChild(error);

                // Clear invalid image
                field.value = '';

                return;
            }

            // Reveal next upload field
            const nextField = uploads[index + 1];

            if (nextField) {

                const nextWrapper = nextField.closest('p');

                if (nextWrapper) {
                    nextWrapper.style.display = 'block';
                }
            }
        });
    });
});


// ==========================================
// IMAGE GALLERY
// ==========================================

document.addEventListener("DOMContentLoaded", function () {

    const mainImage = document.getElementById("currentImage");

    const thumbs = document.querySelectorAll(
        ".gallery-thumbs img"
    );

    const counter = document.getElementById("imageCounter");

    if (!mainImage || !thumbs.length) {
        return;
    }

    let currentIndex = 0;

    const images = Array.from(thumbs).map(img => img.src);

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
        const next = (currentIndex + 1) % images.length;
        updateImage(next);
    };

    window.previousImage = function () {
        const prev =
            (currentIndex - 1 + images.length) % images.length;

        updateImage(prev);
    };

    mainImage.addEventListener("click", function () {
        window.nextImage();
    });

    updateImage(0);
});