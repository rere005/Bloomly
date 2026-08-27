fetch("/cart-data")
    .then(function(response) {
        return response.json();
    })
    .then(function(data) {

        const emptyCart =
            document.getElementById(
                "empty-cart"
            );

        const cartContent =
            document.getElementById(
                "cart-content"
            );

        const cartItems =
            document.getElementById(
                "cart-items"
            );

        const cartTotal =
            document.getElementById(
                "cart-total"
            );

        const template =
            document.getElementById(
                "cart-item-template"
            );

        if (data.items.length === 0) {

            emptyCart.style.display =
                "block";

            cartContent.style.display =
                "none";

            return;
        }

        emptyCart.style.display =
            "none";

        cartContent.style.display =
            "block";

        cartItems.innerHTML = "";

        for (
            let i = 0;
            i < data.items.length;
            i++
        ) {

            const item =
                data.items[i];

            const copy =
                template.content.cloneNode(
                    true
                );

            copy.querySelector(
                ".item-name"
            ).textContent =
                item.name;

            copy.querySelector(
                ".item-price"
            ).textContent =
                item.price +
                " SEK each";

            copy.querySelector(
                ".quantity-number"
            ).textContent =
                item.quantity;

            copy.querySelector(
                ".item-subtotal"
            ).textContent =
                item.subtotal +
                " SEK";

            copy.querySelector(
                ".decrease-bouquet-id"
            ).value =
                item.bouquet_id;

            copy.querySelector(
                ".increase-bouquet-id"
            ).value =
                item.bouquet_id;

            cartItems.appendChild(
                copy
            );
        }

        cartTotal.textContent =
            "Total: " +
            data.total +
            " SEK";
    });