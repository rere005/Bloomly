const resetForm =
    document.getElementById("reset-form");

const password =
    document.getElementById("password");

const confirmPassword =
    document.getElementById("confirm-password");

const passwordError =
    document.getElementById("password-error");


if (resetForm) {

    resetForm.addEventListener(
        "submit",
        function(event) {

            if (
                password.value !==
                confirmPassword.value
            ) {

                event.preventDefault();

                passwordError.textContent =
                    "Passwords do not match.";
            }
            else {

                passwordError.textContent = "";
            }

        }
    );
}