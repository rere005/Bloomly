CREATE TABLE Users (
    user_id INT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    phone VARCHAR(30)
    is_admin BOOLEAN NOT NULL DEFAULT FALSE 
);

CREATE TABLE Bouquets (
    bouquet_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(255),
    price INT NOT NULL,
    category VARCHAR(100)
    stock_quantity INT USIGNED NOT NULL DEFAULT 0
);

CREATE TABLE Carts (
    cart_id INT PRIMARY KEY,
    user_id INT UNIQUE,
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
);

CREATE TABLE Cart_Items (
    cart_item_id INT PRIMARY KEY,
    cart_id INT,
    bouquet_id INT,
    quantity INT NOT NULL,
    FOREIGN KEY (cart_id) REFERENCES Carts(cart_id),
    FOREIGN KEY (bouquet_id) REFERENCES Bouquets(bouquet_id)
);

CREATE TABLE Orders (
    order_id INT PRIMARY KEY,
    user_id INT,
    total_amount INT NOT NULL,
    status VARCHAR(50),
    created_at DATETIME,
    recipient_name VARCHAR(100),
    address VARCHAR(255),
    city VARCHAR(100),
    postal_code VARCHAR(20),
    message VARCHAR(500),
    FOREIGN KEY (user_id) REFERENCES Users(user_id)
);

CREATE TABLE Order_Items (
    order_item_id INT PRIMARY KEY,
    order_id INT,
    bouquet_id INT,
    quantity INT NOT NULL,
    price INT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
    FOREIGN KEY (bouquet_id) REFERENCES Bouquets(bouquet_id)
);

INSERT INTO Bouquets
(bouquet_id, name, description, price, category)
VALUES
(
    1,
    'Blooming Bliss',
    'A soft and colorful bouquet with pink, blue and white flowers.',
    350,
    'Friendship & Happiness'
);

INSERT INTO Bouquets
(bouquet_id, name, description, price, category)
VALUES
(
    2,
    'Lavender Dream',
    'An elegant bouquet with purple and pink flowers.',
    370,
    'Calm & Elegance'
);

INSERT INTO Bouquets
(bouquet_id, name, description, price, category)
VALUES
(
    3,
    'Golden Glow',
    'A cheerful yellow bouquet for celebrations and joyful occasions.',
    360,
    'Joy & Celebration'
);

INSERT INTO Bouquets
(bouquet_id, name, description, price, category)
VALUES
(
    4,
    'Blue Serenity',
    'A beautiful blue bouquet for friendship and support.',
    390,
    'Peace & Comfort'
);

INSERT INTO Bouquets
(bouquet_id, name, description, price, category)
VALUES
(
    5,
    'Blush Bloom',
    'A romantic bouquet with soft pink flowers.',
    380,
    'Love & Romance'
);

INSERT INTO Bouquets
(bouquet_id, name, description, price, category)
VALUES
(
    6,
    'Petal Symphony',
    'A colorful bouquet for celebrations and special occasions.',
    410,
    'Beauty & Harmony'
);

INSERT INTO Bouquets
(bouquet_id, name, description, price, category)
VALUES
(
    7,
    'Pink Harmony',
    'A graceful pink bouquet for birthdays and thank-you gifts.',
    375,
    'Care & Appreciation'
);

INSERT INTO Bouquets
(bouquet_id, name, description, price, category)
VALUES
(
    8,
    'Rose Charm',
    'A charming rose bouquet for anniversaries and loving celebrations.',
    420,
    'Love & Affection'
);

INSERT INTO Bouquets
(bouquet_id, name, description, price, category)
VALUES
(
    9,
    'Velvet Ruby',
    'A rich red bouquet for romantic and special moments.',
    450,
    'Passion & Love'
);