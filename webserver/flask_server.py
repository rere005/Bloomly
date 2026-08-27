from flask import (
    Flask,
    send_from_directory,
    render_template,
    request,
    redirect
)

from flask_login import (
    LoginManager,
    UserMixin,
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

import pymysql.cursors
import smtplib

from email.message import EmailMessage

from itsdangerous import (
    URLSafeTimedSerializer,
    SignatureExpired,
    BadSignature
)


app = Flask(
    __name__,
    template_folder="../pages"
)

app.secret_key = "bloomly-secret-key-2026"


serializer = URLSafeTimedSerializer(
    app.secret_key
)


EMAIL_ADDRESS = "bloomlybyrama@gmail.com"

EMAIL_APP_PASSWORD = (
    "fdajtpgllgkajkym"
)


login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"


def get_connection():

    connection = pymysql.connect(
        host="127.0.0.1",
        user="bloomly_user",
        password="Rama@20052005@Rama",
        database="bloomly",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )

    return connection


def send_reset_email(
    email,
    reset_link
):

    message = EmailMessage()

    message["Subject"] = (
        "Reset your Bloomly password"
    )

    message["From"] = EMAIL_ADDRESS
    message["To"] = email

    message.set_content(
        "Hello,\n\n"
        "Click the link below to reset "
        "your Bloomly password:\n\n"
        + reset_link
        + "\n\n"
        "This link is valid for 30 minutes."
    )

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as server:

        server.login(
            EMAIL_ADDRESS,
            EMAIL_APP_PASSWORD
        )

        server.send_message(
            message
        )


def send_order_email(
    email,
    order_id,
    total,
    items
):

    message = EmailMessage()

    message["Subject"] = (
        "Bloomly order confirmation #"
        + str(order_id)
    )

    message["From"] = EMAIL_ADDRESS
    message["To"] = email

    order_details = ""

    for item in items:

        order_details = (
            order_details
            + item["name"]
            + " x "
            + str(item["quantity"])
            + " - "
            + str(item["price"])
            + " SEK\n"
        )

    message.set_content(
        "Hello,\n\n"
        "Thank you for your Bloomly order!\n\n"
        "Order number: #"
        + str(order_id)
        + "\n\n"
        "Your order:\n"
        + order_details
        + "\nTotal: "
        + str(total)
        + " SEK\n\n"
        "You can follow your order status "
        "from My Orders.\n\n"
        "Bloomly"
    )

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as server:

        server.login(
            EMAIL_ADDRESS,
            EMAIL_APP_PASSWORD
        )

        server.send_message(
            message
        )


def send_cancel_email(
    email,
    order_id
):

    message = EmailMessage()

    message["Subject"] = (
        "Bloomly order cancelled #"
        + str(order_id)
    )

    message["From"] = EMAIL_ADDRESS
    message["To"] = email

    message.set_content(
        "Hello,\n\n"
        "Your Bloomly order #"
        + str(order_id)
        + " has been cancelled.\n\n"
        "The order will remain visible "
        "in your Previous Orders.\n\n"
        "Bloomly"
    )

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465
    ) as server:

        server.login(
            EMAIL_ADDRESS,
            EMAIL_APP_PASSWORD
        )

        server.send_message(
            message
        )


class User(UserMixin):

    def __init__(
        self,
        user_id,
        full_name,
        email
    ):

        self.id = str(
            user_id
        )

        self.full_name = full_name
        self.email = email


@login_manager.user_loader
def load_user(user_id):

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT user_id,
                       full_name,
                       email
                FROM Users
                WHERE user_id = %s
                """,
                (
                    user_id,
                )
            )

            user = cursor.fetchone()

    if user:

        return User(
            user["user_id"],
            user["full_name"],
            user["email"]
        )

    return None


@app.route("/")
@app.route("/index.html")
def home():

    return send_from_directory(
        "../",
        "index.html"
    )


@app.route(
    "/pages/register.html",
    methods=[
        "GET",
        "POST"
    ]
)
def register():

    error = None

    if request.method == "POST":

        full_name = request.form.get(
            "name"
        )

        email = request.form.get(
            "email"
        )

        password = request.form.get(
            "password"
        )

        confirm_password = request.form.get(
            "confirm-password"
        )

        if len(password) < 6:

            error = (
                "Password must be at least "
                "6 characters."
            )

            return render_template(
                "register.html",
                error=error
            )

        has_letter = False
        has_number = False

        for character in password:

            if character.isalpha():
                has_letter = True

            if character.isdigit():
                has_number = True

        if not has_letter or not has_number:

            error = (
                "Password must contain "
                "at least one letter "
                "and one number."
            )

            return render_template(
                "register.html",
                error=error
            )

        if password != confirm_password:

            error = (
                "Passwords do not match."
            )

            return render_template(
                "register.html",
                error=error
            )

        connection = get_connection()

        with connection:

            with connection.cursor() as cursor:

                cursor.execute(
                    """
                    SELECT user_id
                    FROM Users
                    WHERE email = %s
                    """,
                    (
                        email,
                    )
                )

                existing_user = cursor.fetchone()

                if existing_user:

                    error = (
                        "Email already registered."
                    )

                    return render_template(
                        "register.html",
                        error=error
                    )

                cursor.execute(
                    """
                    SELECT MAX(user_id) AS max_id
                    FROM Users
                    """
                )

                result = cursor.fetchone()

                if result["max_id"] is None:

                    user_id = 1

                else:

                    user_id = (
                        result["max_id"]
                        + 1
                    )

                password_hash = (
                    generate_password_hash(
                        password
                    )
                )

                cursor.execute(
                    """
                    INSERT INTO Users
                    (
                        user_id,
                        full_name,
                        email,
                        password_hash
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s
                    )
                    """,
                    (
                        user_id,
                        full_name,
                        email,
                        password_hash
                    )
                )

                connection.commit()

        return redirect(
            "/pages/login.html"
        )

    return render_template(
        "register.html",
        error=error
    )


@app.route(
    "/pages/login.html",
    methods=[
        "GET",
        "POST"
    ]
)
def login():

    if request.method == "POST":

        email = request.form.get(
            "email"
        )

        password = request.form.get(
            "password"
        )

        connection = get_connection()

        with connection:

            with connection.cursor() as cursor:

                cursor.execute(
                    """
                    SELECT *
                    FROM Users
                    WHERE email = %s
                    """,
                    (
                        email,
                    )
                )

                user = cursor.fetchone()

        if (
            user
            and
            check_password_hash(
                user["password_hash"],
                password
            )
        ):

            login_user(
                User(
                    user["user_id"],
                    user["full_name"],
                    user["email"]
                )
            )

            return redirect(
                "/index.html"
            )

        return redirect(
            "/pages/login.html?error=1"
        )

    return send_from_directory(
        "../pages",
        "login.html"
    )


@app.route(
    "/pages/forgot-password.html",
    methods=[
        "GET",
        "POST"
    ]
)
def forgot_password():

    if request.method == "POST":

        email = request.form.get(
            "email"
        )

        connection = get_connection()

        with connection:

            with connection.cursor() as cursor:

                cursor.execute(
                    """
                    SELECT email
                    FROM Users
                    WHERE email = %s
                    """,
                    (
                        email,
                    )
                )

                user = cursor.fetchone()

        if user:

            token = serializer.dumps(
                email,
                salt="password-reset"
            )

            reset_link = (
                "https://bloomly.duckdns.org/"
                "pages/reset-password.html"
                "?token="
                + token
            )

            try:

                send_reset_email(
                    email,
                    reset_link
                )

            except Exception:

                pass

            return redirect(
                "/pages/login.html"
            )

        return redirect(
            "/pages/forgot-password.html"
            "?error=1"
        )

    return send_from_directory(
        "../pages",
        "forgot-password.html"
    )


@app.route(
    "/pages/reset-password.html",
    methods=[
        "GET",
        "POST"
    ]
)
def reset_password():

    token = request.args.get(
        "token"
    )

    if not token:

        return redirect(
            "/pages/forgot-password.html"
        )

    try:

        email = serializer.loads(
            token,
            salt="password-reset",
            max_age=1800
        )

    except SignatureExpired:

        return redirect(
            "/pages/forgot-password.html"
        )

    except BadSignature:

        return redirect(
            "/pages/forgot-password.html"
        )

    if request.method == "POST":

        password = request.form.get(
            "password"
        )

        confirm_password = request.form.get(
            "confirm-password"
        )

        if len(password) < 6:

            return redirect(
                request.url
            )

        has_letter = False
        has_number = False

        for character in password:

            if character.isalpha():
                has_letter = True

            if character.isdigit():
                has_number = True

        if not has_letter or not has_number:

            return redirect(
                request.url
            )

        if password != confirm_password:

            return redirect(
                request.url
            )

        password_hash = (
            generate_password_hash(
                password
            )
        )

        connection = get_connection()

        with connection:

            with connection.cursor() as cursor:

                cursor.execute(
                    """
                    UPDATE Users
                    SET password_hash = %s
                    WHERE email = %s
                    """,
                    (
                        password_hash,
                        email
                    )
                )

                connection.commit()

        return redirect(
            "/pages/login.html?reset=1"
        )

    return send_from_directory(
        "../pages",
        "reset-password.html"
    )


@app.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(
        "/index.html"
    )


@app.route("/account-status")
def account_status():

    return {
        "logged_in":
            current_user.is_authenticated
    }


@app.route("/cart-count")
def cart_count():

    if not current_user.is_authenticated:

        return {
            "item_count": 0
        }

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    SUM(
                        Cart_Items.quantity
                    ) AS item_count
                FROM Carts
                JOIN Cart_Items
                    ON Carts.cart_id =
                    Cart_Items.cart_id
                WHERE Carts.user_id = %s
                """,
                (
                    current_user.id,
                )
            )

            result = cursor.fetchone()

    if result["item_count"] is None:

        item_count = 0

    else:

        item_count = (
            result["item_count"]
        )

    return {
        "item_count": item_count
    }


@app.route("/pages/cart.html")
@login_required
def cart():

    return send_from_directory(
        "../pages",
        "cart.html"
    )


@app.route(
    "/add-to-cart",
    methods=["POST"]
)
@login_required
def add_to_cart():

    bouquet_id = request.form.get(
        "bouquet_id"
    )

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT cart_id
                FROM Carts
                WHERE user_id = %s
                """,
                (
                    current_user.id,
                )
            )

            cart = cursor.fetchone()

            if cart:

                cart_id = (
                    cart["cart_id"]
                )

            else:

                cursor.execute(
                    """
                    SELECT MAX(cart_id)
                        AS max_id
                    FROM Carts
                    """
                )

                result = cursor.fetchone()

                if result["max_id"] is None:

                    cart_id = 1

                else:

                    cart_id = (
                        result["max_id"]
                        + 1
                    )

                cursor.execute(
                    """
                    INSERT INTO Carts
                    (
                        cart_id,
                        user_id
                    )
                    VALUES
                    (
                        %s,
                        %s
                    )
                    """,
                    (
                        cart_id,
                        current_user.id
                    )
                )

            cursor.execute(
                """
                SELECT cart_item_id,
                       quantity
                FROM Cart_Items
                WHERE cart_id = %s
                AND bouquet_id = %s
                """,
                (
                    cart_id,
                    bouquet_id
                )
            )

            cart_item = cursor.fetchone()

            if cart_item:

                cursor.execute(
                    """
                    UPDATE Cart_Items
                    SET quantity =
                        quantity + 1
                    WHERE cart_item_id = %s
                    """,
                    (
                        cart_item[
                            "cart_item_id"
                        ],
                    )
                )

            else:

                cursor.execute(
                    """
                    SELECT MAX(cart_item_id)
                        AS max_id
                    FROM Cart_Items
                    """
                )

                result = cursor.fetchone()

                if result["max_id"] is None:

                    cart_item_id = 1

                else:

                    cart_item_id = (
                        result["max_id"]
                        + 1
                    )

                cursor.execute(
                    """
                    INSERT INTO Cart_Items
                    (
                        cart_item_id,
                        cart_id,
                        bouquet_id,
                        quantity
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s
                    )
                    """,
                    (
                        cart_item_id,
                        cart_id,
                        bouquet_id,
                        1
                    )
                )

            connection.commit()

    return redirect(
        "/pages/cart.html"
    )


@app.route("/cart-data")
@login_required
def cart_data():

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    Bouquets.bouquet_id,
                    Bouquets.name,
                    Bouquets.price,
                    Cart_Items.quantity
                FROM Carts
                JOIN Cart_Items
                    ON Carts.cart_id =
                    Cart_Items.cart_id
                JOIN Bouquets
                    ON Cart_Items.bouquet_id =
                    Bouquets.bouquet_id
                WHERE Carts.user_id = %s
                """,
                (
                    current_user.id,
                )
            )

            items = cursor.fetchall()

    total = 0

    for item in items:

        item["subtotal"] = (
            item["price"]
            *
            item["quantity"]
        )

        total = (
            total
            +
            item["subtotal"]
        )

    return {
        "items": items,
        "total": total
    }

@app.route(
    "/update-cart",
    methods=["POST"]
)
@login_required
def update_cart():

    bouquet_id = request.form.get(
        "bouquet_id"
    )

    action = request.form.get(
        "action"
    )

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    Cart_Items.cart_item_id,
                    Cart_Items.quantity
                FROM Carts
                JOIN Cart_Items
                    ON Carts.cart_id =
                    Cart_Items.cart_id
                WHERE Carts.user_id = %s
                AND Cart_Items.bouquet_id = %s
                """,
                (
                    current_user.id,
                    bouquet_id
                )
            )

            item = cursor.fetchone()

            if item:

                if action == "increase":

                    cursor.execute(
                        """
                        UPDATE Cart_Items
                        SET quantity =
                            quantity + 1
                        WHERE cart_item_id = %s
                        """,
                        (
                            item["cart_item_id"],
                        )
                    )

                elif action == "decrease":

                    if item["quantity"] > 1:

                        cursor.execute(
                            """
                            UPDATE Cart_Items
                            SET quantity =
                                quantity - 1
                            WHERE cart_item_id = %s
                            """,
                            (
                                item["cart_item_id"],
                            )
                        )

                    else:

                        cursor.execute(
                            """
                            DELETE FROM Cart_Items
                            WHERE cart_item_id = %s
                            """,
                            (
                                item["cart_item_id"],
                            )
                        )

                connection.commit()

    return redirect(
        "/pages/cart.html"
    )


@app.route("/pages/checkout.html")
@login_required
def checkout():

    return send_from_directory(
        "../pages",
        "checkout.html"
    )


@app.route(
    "/place-order",
    methods=["POST"]
)
@login_required
def place_order():

    recipient_name = request.form.get(
        "recipient-name"
    )

    address = request.form.get(
        "address"
    )

    city = request.form.get(
        "city"
    )

    postal_code = request.form.get(
        "postal-code"
    )

    message = request.form.get(
        "message"
    )

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    Carts.cart_id,
                    Cart_Items.bouquet_id,
                    Cart_Items.quantity,
                    Bouquets.name,
                    Bouquets.price
                FROM Carts
                JOIN Cart_Items
                    ON Carts.cart_id =
                    Cart_Items.cart_id
                JOIN Bouquets
                    ON Cart_Items.bouquet_id =
                    Bouquets.bouquet_id
                WHERE Carts.user_id = %s
                """,
                (
                    current_user.id,
                )
            )

            items = cursor.fetchall()

            if len(items) == 0:

                return redirect(
                    "/pages/cart.html"
                )

            total = 0

            for item in items:

                total = (
                    total
                    +
                    item["price"]
                    *
                    item["quantity"]
                )

            cursor.execute(
                """
                SELECT MAX(order_id)
                    AS max_id
                FROM Orders
                """
            )

            result = cursor.fetchone()

            if result["max_id"] is None:

                order_id = 1

            else:

                order_id = (
                    result["max_id"]
                    + 1
                )

            cursor.execute(
                """
                INSERT INTO Orders
                (
                    order_id,
                    user_id,
                    total_amount,
                    status,
                    created_at,
                    recipient_name,
                    address,
                    city,
                    postal_code,
                    message
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s,
                    NOW(),
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
                """,
                (
                    order_id,
                    current_user.id,
                    total,
                    "Placed",
                    recipient_name,
                    address,
                    city,
                    postal_code,
                    message
                )
            )

            cursor.execute(
                """
                SELECT MAX(order_item_id)
                    AS max_id
                FROM Order_Items
                """
            )

            result = cursor.fetchone()

            if result["max_id"] is None:

                order_item_id = 0

            else:

                order_item_id = (
                    result["max_id"]
                )

            for item in items:

                order_item_id = (
                    order_item_id
                    + 1
                )

                cursor.execute(
                    """
                    INSERT INTO Order_Items
                    (
                        order_item_id,
                        order_id,
                        bouquet_id,
                        quantity,
                        price
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s
                    )
                    """,
                    (
                        order_item_id,
                        order_id,
                        item["bouquet_id"],
                        item["quantity"],
                        item["price"]
                    )
                )

            cursor.execute(
                """
                DELETE FROM Cart_Items
                WHERE cart_id = %s
                """,
                (
                    items[0]["cart_id"],
                )
            )

            connection.commit()

    try:

        send_order_email(
            current_user.email,
            order_id,
            total,
            items
        )

    except Exception:

        pass

    return redirect(
        "/pages/success.html"
    )


@app.route("/pages/my-orders.html")
@login_required
def my_orders():

    return send_from_directory(
        "../pages",
        "my-orders.html"
    )


@app.route("/orders-data")
@login_required
def orders_data():

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    order_id,
                    total_amount,
                    status,
                    created_at,
                    TIMESTAMPDIFF(
                        SECOND,
                        created_at,
                        NOW()
                    ) AS age_seconds
                FROM Orders
                WHERE user_id = %s
                ORDER BY created_at DESC
                """,
                (
                    current_user.id,
                )
            )

            orders = cursor.fetchall()

            for order in orders:

                if (
                    order["status"]
                    ==
                    "Cancelled"
                ):

                    continue

                age = (
                    order["age_seconds"]
                )

                if age < 15:

                    new_status = (
                        "Placed"
                    )

                elif age < 25:

                    new_status = (
                        "Preparing"
                    )

                elif age < 40:

                    new_status = (
                        "Out for delivery"
                    )

                else:

                    new_status = (
                        "Delivered"
                    )

                if (
                    order["status"]
                    !=
                    new_status
                ):

                    cursor.execute(
                        """
                        UPDATE Orders
                        SET status = %s
                        WHERE order_id = %s
                        AND user_id = %s
                        """,
                        (
                            new_status,
                            order[
                                "order_id"
                            ],
                            current_user.id
                        )
                    )

                    order["status"] = (
                        new_status
                    )

            connection.commit()

    return {
        "orders": orders
    }


@app.route(
    "/cancel-order",
    methods=["POST"]
)
@login_required
def cancel_order():

    order_id = request.form.get(
        "order_id"
    )

    cancelled = False

    connection = get_connection()

    with connection:

        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT
                    order_id,
                    status
                FROM Orders
                WHERE order_id = %s
                AND user_id = %s
                """,
                (
                    order_id,
                    current_user.id
                )
            )

            order = cursor.fetchone()

            if order:

                if (
                    order["status"]
                    != "Delivered"
                    and
                    order["status"]
                    != "Cancelled"
                ):

                    cursor.execute(
                        """
                        UPDATE Orders
                        SET status = %s
                        WHERE order_id = %s
                        AND user_id = %s
                        """,
                        (
                            "Cancelled",
                            order_id,
                            current_user.id
                        )
                    )

                    connection.commit()

                    cancelled = True

    if cancelled:

        try:

            send_cancel_email(
                current_user.email,
                order_id
            )

        except Exception:

            pass

    return redirect(
        "/pages/my-orders.html"
    )


@app.route("/pages/success.html")
@login_required
def success():

    return send_from_directory(
        "../pages",
        "success.html"
    )


@app.route(
    "/pages/<path:filename>"
)
def pages(filename):

    return send_from_directory(
        "../pages",
        filename
    )


@app.route(
    "/css/<path:filename>"
)
def css(filename):

    return send_from_directory(
        "../css",
        filename
    )


@app.route(
    "/js/<path:filename>"
)
def js(filename):

    return send_from_directory(
        "../js",
        filename
    )


@app.route(
    "/images/<path:filename>"
)
def images(filename):

    return send_from_directory(
        "../images",
        filename
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=8000,
        debug=True
    )