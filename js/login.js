const loginMessage =
    document.getElementById("login-message");

const url =
    window.location.search;


if (url === "?error=1") {

    loginMessage.textContent =
        "Invalid email or password.";
}

else if (url === "?reset=1") {

    loginMessage.textContent =
        "Password changed successfully. Please login.";
}