const forgotForm =
    document.getElementById("forgot-form");

const emailInput =
    document.getElementById("email");

const emailError =
    document.getElementById("email-error");

const url =
    window.location.search;


if (url === "?error=1") {

    emailError.textContent =
        "Email not found.";
}


if (forgotForm) {

    forgotForm.addEventListener(
        "submit",
        function(event) {

            if (emailInput.value === "") {

                event.preventDefault();

                emailError.textContent =
                    "Please enter your email.";
            }
            else {

                emailError.textContent = "";
            }

        }
    );
}