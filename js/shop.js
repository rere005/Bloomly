fetch("/api/bouquets")

    .then(function(response) {

        return response.json();
    })

    .then(function(data) {

        document.getElementById(
            "bouquet-name-1"
        ).textContent =
            data.bouquets[0].name;

        document.getElementById(
            "bouquet-price-1"
        ).textContent =
            data.bouquets[0].price + " SEK";


        document.getElementById(
            "bouquet-name-2"
        ).textContent =
            data.bouquets[1].name;

        document.getElementById(
            "bouquet-price-2"
        ).textContent =
            data.bouquets[1].price + " SEK";


        document.getElementById(
            "bouquet-name-3"
        ).textContent =
            data.bouquets[2].name;

        document.getElementById(
            "bouquet-price-3"
        ).textContent =
            data.bouquets[2].price + " SEK";


        document.getElementById(
            "bouquet-name-4"
        ).textContent =
            data.bouquets[3].name;

        document.getElementById(
            "bouquet-price-4"
        ).textContent =
            data.bouquets[3].price + " SEK";


        document.getElementById(
            "bouquet-name-5"
        ).textContent =
            data.bouquets[4].name;

        document.getElementById(
            "bouquet-price-5"
        ).textContent =
            data.bouquets[4].price + " SEK";


        document.getElementById(
            "bouquet-name-6"
        ).textContent =
            data.bouquets[5].name;

        document.getElementById(
            "bouquet-price-6"
        ).textContent =
            data.bouquets[5].price + " SEK";


        document.getElementById(
            "bouquet-name-7"
        ).textContent =
            data.bouquets[6].name;

        document.getElementById(
            "bouquet-price-7"
        ).textContent =
            data.bouquets[6].price + " SEK";


        document.getElementById(
            "bouquet-name-8"
        ).textContent =
            data.bouquets[7].name;

        document.getElementById(
            "bouquet-price-8"
        ).textContent =
            data.bouquets[7].price + " SEK";


        document.getElementById(
            "bouquet-name-9"
        ).textContent =
            data.bouquets[8].name;

        document.getElementById(
            "bouquet-price-9"
        ).textContent =
            data.bouquets[8].price + " SEK";
    });