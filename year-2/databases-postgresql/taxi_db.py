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

def run_taxi_system():
    connection = None
    try:
        connection = psycopg2.connect(**DB_CONFIG)
        connection.autocommit = False
        cursor = connection.cursor()
        print(" Успішне підключення до бази даних.")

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
        """)
        connection.commit()
        print(" Таблиці успішно створені.")

        cursor.execute("""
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
                ('Сергій Ткаченко', '+380508887766', 'CD654321', 'active');

            INSERT INTO cars (driver_id, brand, model, plate_number, year) VALUES
                (1, 'Toyota', 'Camry', 'AE1234AB', 2020),
                (2, 'Skoda', 'Octavia', 'AE5678CE', 2019);
        """)
        connection.commit()
        print(" Початкові дані додано.")

        print("\n=== Виконання 5 варіацій SELECT ===")

        print("\n1. Вивести всіх клієнтів:")
        cursor.execute("SELECT * FROM clients ORDER BY full_name ASC;")
        for row in cursor.fetchall():
            print(row)

        print("\n2. Клієнти, чий номер починається на +38067:")
        cursor.execute("SELECT * FROM clients WHERE phone LIKE '+38067%';")
        for row in cursor.fetchall():
            print(row)

        print("\n3. Статистика по водіях:")
        cursor.execute("""
            SELECT d.full_name AS driver,
                c.plate_number,
                COUNT(o.order_id) AS orders_count,
                COALESCE(SUM(o.total_cost), 0) AS total_earned
            FROM drivers d
            LEFT JOIN cars c ON c.driver_id = d.driver_id
            LEFT JOIN orders o ON o.driver_id = d.driver_id
            GROUP BY d.full_name, c.plate_number
            ORDER BY total_earned DESC;
        """)
        for row in cursor.fetchall():
            print(row)

        print("\n4. Автомобілі певних марок 2018-2022 років випуску.")
        cursor.execute("""
            SELECT brand, model, year, plate_number
            FROM cars 
            WHERE brand IN ('Toyota', 'Skoda', 'Volkswagen')
                AND year BETWEEN 2018 AND 2022;
        """)
        for row in cursor.fetchall():
            print(row)

        print("\n5. Топ-5 розрахункових поїздок за стандартним/комфортним тарифом:")
        cursor.execute("""
            SELECT o.order_id, c.full_name, t.name AS tariff, o.distance_km,
                   t.base_price + o.distance_km * t.price_per_km AS calculated_cost
            FROM orders o
            JOIN clients c ON o.client_id = c.client_id
            JOIN tariffs t ON o.tariff_id = t.tariff_id
            WHERE t.name IN ('Standard', 'Comfort')
            ORDER BY calculated_cost DESC
            LIMIT 5;
        """)
        for row in cursor.fetchall():
            print(row)

        print("\n=== Операцій UPDATE ===")
        cursor.execute("UPDATE drivers SET status = 'on_shift' WHERE driver_id = 1;")
        connection.commit()
        print(" Статус водія з ID 1 оновлено на 'on_shift'.")


        print("\n=== Створення та виклик PL/pgSQL процедур ===")

        cursor.execute("""
            CREATE OR REPLACE FUNCTION calc_order_cost(p_tariff_id INT, p_distance_km NUMERIC)
            RETURNS NUMERIC AS $$
            DECLARE
                v_base NUMERIC;
                v_km   NUMERIC;
                v_cost NUMERIC;
            BEGIN
                SELECT base_price, price_per_km INTO v_base, v_km
                FROM tariffs WHERE tariff_id = p_tariff_id;

                v_cost := v_base + p_distance_km * v_km;

                IF p_distance_km >= 30 THEN v_cost := v_cost * 0.90;
                ELSIF p_distance_km >= 15 THEN v_cost := v_cost * 0.95;
                END IF;
              
                RETURN ROUND(v_cost, 2);
            END;
            $$ LANGUAGE plpgsql;
        """)
        connection.commit()

        cursor.execute("SELECT calc_order_cost(2, 20);")
        cost_result = cursor.fetchone()[0]
        print(f" Результат виконання функції calc_order_cost(2, 20) через Python: {cost_result} грн")

    except (Exception, Error) as error:
        print(" Помилка при роботі з PostgreSQL:", error)
        if connection:
            connection.rollback()
    finally:
        if connection:
            cursor.close()
            connection.close()
            print("\n Підключення до БД закрито.")

if __name__ == "__main__":
    run_taxi_system()