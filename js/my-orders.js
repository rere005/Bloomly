function loadOrders() {

    fetch("/orders-data")

        .then(function(response) {
            return response.json();
        })

        .then(function(data) {

            const emptyOrders =
                document.getElementById("empty-orders");

            const ordersContent =
                document.getElementById("orders-content");

            if (data.orders.length === 0) {

                emptyOrders.style.display = "block";

                ordersContent.innerHTML = "";

                return;
            }

            emptyOrders.style.display = "none";

            let currentOrders = "";
            let previousOrders = "";


            for (
                let i = 0;
                i < data.orders.length;
                i++
            ) {

                const order = data.orders[i];

                let orderCard =
                    "<div class='order-card'>" +

                    "<h2>Order #" +
                    order.order_id +
                    "</h2>" +

                    "<p>Date: " +
                    order.created_at +
                    "</p>" +

                    "<p>Status: " +
                    order.status +
                    "</p>" +

                    "<p class='order-total'>Total: " +
                    order.total_amount +
                    " SEK</p>";


                if (
                    order.status !== "Delivered" &&
                    order.status !== "Cancelled"
                ) {

                    orderCard =
                        orderCard +

                        "<form method='POST' action='/cancel-order'>" +

                        "<input " +
                        "type='hidden' " +
                        "name='order_id' " +
                        "value='" +
                        order.order_id +
                        "'>" +

                        "<button " +
                        "type='submit' " +
                        "class='cancel-order-button'>" +

                        "Cancel order" +

                        "</button>" +

                        "</form>";

                }


                orderCard =
                    orderCard +
                    "</div>";


                if (
                    order.status === "Delivered" ||
                    order.status === "Cancelled"
                ) {

                    previousOrders =
                        previousOrders +
                        orderCard;

                }
                else {

                    currentOrders =
                        currentOrders +
                        orderCard;

                }

            }


            let result = "";


            if (currentOrders !== "") {

                result =
                    result +

                    "<h2 class='orders-section-title'>" +
                    "Current Orders" +
                    "</h2>" +

                    currentOrders;

            }


            if (previousOrders !== "") {

                result =
                    result +

                    "<h2 class='orders-section-title previous-title'>" +
                    "Previous Orders" +
                    "</h2>" +

                    previousOrders;

            }


            ordersContent.innerHTML = result;

        });

}


loadOrders();


setInterval(
    loadOrders,
    10000
);