import os
import psycopg2
from psycopg2 import Error

DB_CONFIG = {
    "dbname": "postgres",
    "user": "postgres",
    "password": os.getenv("DB_PASSWORD", "your_password"),
    "host": "localhost",
    "port": "5432"
}

def print_query(cursor, title, sql):
    print(f"\n--- {title} ---")
    cursor.execute(sql)
    rows = cursor.fetchall()
    if not rows:
        print("(порожній результат)")
        return
    for row in rows:
        print(row)

def run_joins():
    connection = None
    try:
        connection = psycopg2.connect(**DB_CONFIG)
        connection.autocommit = False
        cursor = connection.cursor()
        print("Успішне підключення до бази даних.")

        cursor.execute("""
            DROP TABLE IF EXISTS payments, orders, cars, drivers, tariffs, clients CASCADE;

            CREATE TABLE clients (
                client_id SERIAL PRIMARY KEY,
                full_name VARCHAR(100) NOT NULL,
                phone VARCHAR(20) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE tariffs (
                tariff_id SERIAL PRIMARY KEY,
                name VARCHAR(50) NOT NULL,
                base_price NUMERIC(10, 2) NOT NULL,
                price_per_km NUMERIC(10, 2) NOT NULL
            );

            CREATE TABLE drivers (
                driver_id SERIAL PRIMARY KEY,
                full_name VARCHAR(100) NOT NULL,
                phone VARCHAR(20) NOT NULL,
                license_number VARCHAR(50) UNIQUE NOT NULL,
                status VARCHAR(20) DEFAULT 'active'
            );

            CREATE TABLE cars (
                car_id SERIAL PRIMARY KEY,
                driver_id INT REFERENCES drivers(driver_id) ON DELETE SET NULL,
                brand VARCHAR(50) NOT NULL,
                model VARCHAR(50) NOT NULL,
                plate_number VARCHAR(20) UNIQUE NOT NULL,
                year INT
            );

            CREATE TABLE orders (
                order_id SERIAL PRIMARY KEY,
                client_id INT NOT NULL REFERENCES clients(client_id) ON DELETE CASCADE,
                driver_id INT REFERENCES drivers(driver_id) ON DELETE SET NULL,
                tariff_id INT NOT NULL REFERENCES tariffs(tariff_id),
                pickup_location VARCHAR(255) NOT NULL,
                dropoff_location VARCHAR(255) NOT NULL,
                distance_km NUMERIC(8, 2),
                total_cost NUMERIC(10, 2),
                status VARCHAR(20) DEFAULT 'Pending'
            );

            CREATE TABLE payments (
                payment_id SERIAL PRIMARY KEY,
                order_id INT UNIQUE NOT NULL REFERENCES orders(order_id) ON DELETE CASCADE,
                amount NUMERIC(10, 2) NOT NULL,
                payment_method VARCHAR(30) NOT NULL,
                status VARCHAR(20) DEFAULT 'Completed'
            );

            INSERT INTO clients (full_name, phone) VALUES
                ('Олексій Коваленко', '+380671112233'),
                ('Марія Мельник', '+380502223344'),
                ('Іван Шевченко', '+380633334455');

            INSERT INTO tariffs (name, base_price, price_per_km) VALUES
                ('Standard', 50.00, 12.00),
                ('Comfort', 80.00, 18.00),
                ('Business', 150.00, 30.00);

            INSERT INTO drivers (full_name, phone, license_number, status) VALUES
                ('Андрій Бондаренко', '+380679998877', 'AB123456', 'active'),
                ('Сергій Ткаченко', '+380508887766', 'CD654321', 'active'),
                ('Олена Мороз', '+380991110022', 'EF987654', 'active');

            INSERT INTO cars (driver_id, brand, model, plate_number, year) VALUES
                (1, 'Toyota', 'Camry', 'AE1234AB', 2020),
                (2, 'Skoda', 'Octavia', 'AE5678CE', 2019),
                (NULL, 'Volkswagen', 'Passat', 'AE9999AA', 2021);

            INSERT INTO orders (client_id, driver_id, tariff_id, pickup_location, dropoff_location, distance_km, total_cost, status) VALUES
                (1, 1, 2, 'вул. Хрещатик, 1', 'просп. Перемоги, 15', 10.00, 230.00, 'Completed'),
                (2, 2, 1, 'просп. Гагаріна, 10', 'вул. Робоча, 45', 5.00, 110.00, 'Completed'),
                (1, 1, 1, 'вул. Січових Стрільців, 20', 'пл. Соборна, 4', 8.00, 146.00, 'Pending');

            INSERT INTO payments (order_id, amount, payment_method, status) VALUES
                (1, 230.00, 'Картка', 'Completed'),
                (2, 110.00, 'Готівка', 'Completed');
        """)
        connection.commit()
        print("Схему та початкові дані створено.")

        print_query(
            cursor,
            "INNER JOIN: Замовлення з клієнтами та тарифами",
            """
            SELECT o.order_id, c.full_name AS client, t.name AS tariff,
                   o.pickup_location, o.total_cost, o.status
            FROM orders o
            INNER JOIN clients c ON o.client_id = c.client_id
            INNER JOIN tariffs t ON o.tariff_id = t.tariff_id
            ORDER BY o.order_id;
            """
        )

        print_query(
            cursor,
            "LEFT JOIN: Усі клієнти та їхні замовлення (включно з тими, у кого 0 замовлень)",
            """
            SELECT c.client_id, c.full_name, o.order_id, o.total_cost
            FROM clients c
            LEFT JOIN orders o ON c.client_id = o.client_id
            ORDER BY c.client_id, o.order_id;
            """
        )

        print_query(
            cursor,
            "RIGHT JOIN: Усі замовлення та їхні оплати (NULL, якщо оплати ще немає)",
            """
            SELECT o.order_id, o.status AS order_status, o.total_cost,
                   p.payment_method, p.status AS payment_status
            FROM payments p
            RIGHT JOIN orders o ON p.order_id = o.order_id
            ORDER BY o.order_id;
            """
        )

        print_query(
            cursor,
            "FULL JOIN: Усі водії та всі авто (водії без авто та авто без водія)",
            """
            SELECT d.driver_id, d.full_name AS driver,
                   c.car_id, c.brand, c.model, c.plate_number
            FROM drivers d
            FULL JOIN cars c ON d.driver_id = c.driver_id
            ORDER BY d.driver_id NULLS LAST, c.car_id;
            """
        )

    except (Exception, Error) as error:
        print("Помилка при роботі з PostgreSQL:", error)
        if connection:
            connection.rollback()
    finally:
        if connection:
            cursor.close()
            connection.close()
            print("\nПідключення до БД закрито.")

if __name__ == "__main__":
    run_joins()