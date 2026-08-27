const accountLink =
    document.getElementById("account-link");

const logoutLink =
    document.getElementById("logout-link");

const cartCount =
    document.getElementById("cart-count");


if (accountLink) {

    fetch("/account-status")

        .then(function(response) {
            return response.json();
        })

        .then(function(data) {

            if (data.logged_in) {

                accountLink.textContent = "My Orders";

                accountLink.href =
                    "/pages/my-orders.html";

                if (logoutLink) {
                    logoutLink.style.display =
                        "inline";
                }

            }

        });

}


if (cartCount) {

    fetch("/cart-count")

        .then(function(response) {
            return response.json();
        })

        .then(function(data) {

            if (data.item_count > 0) {

                cartCount.textContent =
                    data.item_count;

                cartCount.style.display =
                    "inline-block";

            }
            else {

                cartCount.style.display =
                    "none";

            }

        });

}