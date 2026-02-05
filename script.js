document.addEventListener("DOMContentLoaded", function () {
    const openBtn = document.querySelector(".open-btn");
    const card = document.getElementById("card");
    const letter = document.getElementById("letter");
    const musica = document.getElementById("musica");

    openBtn.addEventListener("click", function () {
        card.classList.add("hidden");
        letter.classList.remove("hidden");

        // Reproducir música
        if (musica) {
            musica.play().catch((error) => {
                console.log("Error al reproducir la música:", error);
            });
        }
    });
});
