document.addEventListener("DOMContentLoaded", () => {

    const fileInput =
        document.getElementById("datasetFile");

    const uploadButton =
        document.getElementById("uploadButton");

    const status =
        document.getElementById("uploadStatus");

    uploadButton.addEventListener("click", () => {

        if (!fileInput.files.length) {

            status.textContent =
                "Please select a dataset first.";

            return;
        }

        const file = fileInput.files[0];

        status.textContent =
            Selected: ;

        console.log("Dataset selected:", file.name);

    });

});
