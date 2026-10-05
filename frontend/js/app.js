document.addEventListener("DOMContentLoaded", () => {

    console.log("Analysia initialized.");

    const button = document.getElementById("getStarted");

    if (button) {

        button.addEventListener("click", () => {

            window.location.href = "pages/upload.html";

        });

    }

});
