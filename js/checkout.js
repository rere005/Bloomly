fetch("/cart-data")
    .then(function(response) {
        return response.json();
    })
    .then(function(data) {

        let checkoutItems = "";

        for (let i = 0; i < data.items.length; i++) {

            checkoutItems =
                checkoutItems +
                "<p>" +
                data.items[i].name +
                " - " +
                data.items[i].quantity +
                " x " +
                data.items[i].price +
                " SEK" +
                "</p>";
        }

        document.getElementById("checkout-items").innerHTML =
            checkoutItems;

        document.getElementById("checkout-total").textContent =
            "Total: " + data.total + " SEK";
    });