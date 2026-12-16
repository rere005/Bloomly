const url = window.location.search;

const bouquetImage =
    document.getElementById("bouquet-image");

const bouquetName =
    document.getElementById("bouquet-name");

const bouquetDescription =
    document.getElementById("bouquet-description");

const bouquetPrice =
    document.getElementById("bouquet-price");

const bouquetCategory =
    document.getElementById("bouquet-category");

const bouquetStory =
    document.getElementById("bouquet-story");

const bouquetIdInput =
    document.getElementById("bouquet-id");


const bouquetStock =                           
    document.getElementById("bouquet-stock");  
                                               
                                               
const addCartButton =                          
    document.getElementById("add-cart-button");
                                                                                            
                                               
let bouquetId = 1;                             

if (url === "?id=1") {

    bouquetId = 1;

    bouquetImage.src =
        "../images/blooming-bliss.png";

    bouquetStory.textContent =
        "A joyful mix of soft pink, blue and white flowers. Blooming Bliss is a cheerful gift made to brighten someone's day.";
}

else if (url === "?id=2") {

    bouquetId = 2;

    bouquetImage.src =
        "../images/lavender-dream.png";

    bouquetStory.textContent =
        "Soft purple and pink flowers give Lavender Dream a calm and elegant feeling. A beautiful choice for someone special.";
}

else if (url === "?id=3") {

    bouquetId = 3;

    bouquetImage.src =
        "../images/golden-glow.png";

    bouquetStory.textContent =
        "Golden Glow is filled with warm yellow flowers that bring happiness and energy. Perfect for celebrations and joyful moments.";
}

else if (url === "?id=4") {

    bouquetId = 4;

    bouquetImage.src =
        "../images/blue-serenity.png";

    bouquetStory.textContent =
        "Blue Serenity combines beautiful blue flowers with a peaceful feeling. A thoughtful bouquet for comfort, friendship and support.";
}

else if (url === "?id=5") {

    bouquetId = 5;

    bouquetImage.src =
        "../images/blush-bloom.png";

    bouquetStory.textContent =
        "Blush Bloom is filled with soft pink flowers and a romantic touch. A lovely gift for someone close to your heart.";
}

else if (url === "?id=6") {

    bouquetId = 6;

    bouquetImage.src =
        "../images/petal-symphony.png";

    bouquetStory.textContent =
        "Petal Symphony brings different colors and flowers together in harmony. A lively bouquet for birthdays and special celebrations.";
}

else if (url === "?id=7") {

    bouquetId = 7;

    bouquetImage.src =
        "../images/pink-harmony.png";

    bouquetStory.textContent =
        "Pink Harmony has a soft and graceful look with beautiful pink flowers. A sweet way to show care and appreciation.";
}

else if (url === "?id=8") {

    bouquetId = 8;

    bouquetImage.src =
        "../images/rose-charm.png";

    bouquetStory.textContent =
        "Rose Charm is a romantic bouquet with beautiful roses and an elegant feeling. Perfect for love, anniversaries and meaningful moments.";
}

else if (url === "?id=9") {

    bouquetId = 9;

    bouquetImage.src =
        "../images/velvet-ruby.png";

    bouquetStory.textContent =
        "Velvet Ruby is a rich red bouquet with a bold and romantic look. A beautiful choice for love and unforgettable occasions.";
}


bouquetIdInput.value = bouquetId;


fetch("/api/bouquets/" + bouquetId)

    .then(function(response) {

        return response.json();
    })

    .then(function(data) {

        bouquetName.textContent =
            data.bouquet.name;

        bouquetDescription.textContent =
            data.bouquet.description;

        bouquetPrice.textContent =
            data.bouquet.price + " SEK";

        bouquetCategory.textContent =
            data.bouquet.category;

        if (data.bouquet.stock_quantity > 0){
            bouquetStock.textContent =
                "In stock: " + data.bouquet.stock_quantity;

            addCartButton.disabled = false;
        }

        else{
            bouquetStock.textContent = 
            "Out of stock";

            addCartButton.disabled = true;
        }
    });