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
('Сергій Ткаченко', '+380508887766', 'CD654321', 'active');

INSERT INTO cars (driver_id, brand, model, plate_number, year) VALUES
(1, 'Toyota', 'Camry', 'AE1234AB', 2020),
(2, 'Skoda', 'Octavia', 'AE5678CE', 2019);

INSERT INTO orders (client_id, driver_id, tariff_id, pickup_location, dropoff_location, distance_km, total_cost, status) VALUES
(1, 1, 2, 'вул. Хрещатик, 1', 'просп. Перемоги, 15', 10.00, 230.00, 'Completed'),
(2, 2, 1, 'просп. Гагаріна, 10', 'вул. Робоча, 45', 5.00, 110.00, 'Completed');

INSERT INTO payments (order_id, amount, payment_method, status) VALUES
(1, 230.00, 'Картка', 'Completed'),
(2, 110.00, 'Готівка', 'Completed');

SELECT * FROM clients;
SELECT * FROM tariffs;
SELECT * FROM drivers;
SELECT * FROM cars;
SELECT * FROM orders;
SELECT * FROM payments;


-- clients
SELECT * FROM clients 
ORDER BY full_name ASC;

SELECT * FROM clients 
WHERE full_name LIKE '%Коваленко%';

SELECT * FROM clients 
WHERE phone LIKE '+38067%' OR phone LIKE '+38063%';

SELECT client_id, full_name, phone 
FROM clients 
WHERE client_id BETWEEN 1 AND 5;

SELECT * FROM clients 
WHERE client_id IN (1, 2, 3) 
ORDER BY client_id DESC 
LIMIT 2;


-- tariffs
SELECT * FROM tariffs 
ORDER BY price_per_km DESC;

SELECT * FROM tariffs 
WHERE base_price BETWEEN 50.00 AND 100.00;

SELECT * FROM tariffs 
WHERE name LIKE 'Comfort%';

SELECT name, price_per_km 
FROM tariffs 
WHERE price_per_km > 15.00 
ORDER BY price_per_km ASC;

SELECT * FROM tariffs 
WHERE name IN ('Standard', 'Business');


-- drivers
SELECT * FROM drivers 
WHERE status = 'active' 
ORDER BY full_name ASC;

SELECT full_name, license_number 
FROM drivers 
WHERE license_number LIKE 'AB%';

SELECT * FROM drivers 
WHERE status IN ('active', 'on_shift');

SELECT * FROM drivers 
WHERE driver_id BETWEEN 1 AND 10;

SELECT * FROM drivers 
WHERE full_name LIKE '%енко' 
ORDER BY driver_id DESC;


-- cars
SELECT * FROM cars 
WHERE year BETWEEN 2018 AND 2022;

SELECT brand, model, plate_number 
FROM cars 
WHERE brand IN ('Toyota', 'Skoda', 'Volkswagen');

SELECT * FROM cars 
WHERE plate_number LIKE 'AE%';

SELECT * FROM cars 
ORDER BY year DESC, brand ASC;

SELECT * FROM cars 
WHERE driver_id IS NOT NULL AND driver_id IN (1, 2) 
ORDER BY car_id;


-- orders
SELECT * FROM orders 
ORDER BY total_cost DESC;

SELECT order_id, distance_km, total_cost 
FROM orders 
WHERE distance_km BETWEEN 5.00 AND 15.00;

SELECT * FROM orders 
WHERE pickup_location LIKE '%просп.%';

SELECT * FROM orders 
WHERE status = 'Completed' AND tariff_id IN (1, 2);

SELECT * FROM orders 
WHERE client_id = 1 AND total_cost > 100.00 
ORDER BY total_cost DESC;


-- payments
SELECT * FROM payments 
WHERE amount BETWEEN 100.00 AND 300.00 
ORDER BY amount ASC;

SELECT * FROM payments 
WHERE payment_method IN ('Картка', 'Готівка');

SELECT * FROM payments 
WHERE status = 'Completed' 
ORDER BY payment_id DESC;

SELECT * FROM payments 
WHERE payment_method LIKE 'Карт%';

SELECT order_id, amount, payment_method 
FROM payments 
WHERE order_id IN (1, 2, 3) AND amount > 50.00;

-- 1. INNER JOIN: замовлення з іменами клієнтів (сортування за вартістю)
SELECT o.order_id, c.full_name, o.pickup_location, o.total_cost
FROM orders o
JOIN clients c ON o.client_id = c.client_id
ORDER BY o.total_cost DESC;

-- 2. INNER JOIN + LIKE: завершені замовлення, де водій має прізвище на "-енко"
SELECT o.order_id, d.full_name AS driver, o.dropoff_location, o.status
FROM orders o
JOIN drivers d ON o.driver_id = d.driver_id
WHERE o.status = 'Completed' AND d.full_name LIKE '%енко'
ORDER BY o.order_id;

-- 3. INNER JOIN (payments + orders + clients) + BETWEEN
SELECT p.payment_id, c.full_name, o.pickup_location, p.amount, p.payment_method
FROM payments p
JOIN orders o  ON p.order_id = o.order_id
JOIN clients c ON o.client_id = c.client_id
WHERE p.amount BETWEEN 100.00 AND 300.00
ORDER BY p.amount ASC;

-- 4. INNER JOIN + IN: авто та їхні водії
SELECT c.brand, c.model, c.plate_number, d.full_name AS driver
FROM cars c
JOIN drivers d ON c.driver_id = d.driver_id
WHERE c.brand IN ('Toyota', 'Skoda', 'Volkswagen')
ORDER BY c.year DESC;

-- 5. LEFT JOIN + IS NULL: клієнти, які ще не робили замовлень
SELECT c.client_id, c.full_name, c.phone
FROM clients c
LEFT JOIN orders o ON c.client_id = o.client_id
WHERE o.order_id IS NULL;

-- 6. LEFT JOIN (drivers + cars + orders) + GROUP BY
SELECT d.full_name AS driver,
       c.plate_number,
       COUNT(o.order_id) AS orders_count,
       COALESCE(SUM(o.total_cost), 0) AS total_earned
FROM drivers d
LEFT JOIN cars c   ON c.driver_id = d.driver_id
LEFT JOIN orders o ON o.driver_id = d.driver_id
GROUP BY d.full_name, c.plate_number
ORDER BY total_earned DESC;

-- 7. RIGHT JOIN: усі тарифи, навіть якщо за ними не було замовлень
SELECT t.name AS tariff, COUNT(o.order_id) AS orders_count
FROM orders o
RIGHT JOIN tariffs t ON o.tariff_id = t.tariff_id
GROUP BY t.name
ORDER BY orders_count DESC;

-- 8. RIGHT JOIN: усі замовлення та їхні оплати (NULL, якщо оплати немає)
SELECT o.order_id, o.total_cost, p.payment_method, p.status AS payment_status
FROM payments p
RIGHT JOIN orders o ON p.order_id = o.order_id
ORDER BY o.order_id;

-- 9. FULL JOIN: усі клієнти та всі замовлення (включно з тими, що без пари)
SELECT c.full_name, o.order_id, o.total_cost
FROM clients c
FULL JOIN orders o ON c.client_id = o.client_id
ORDER BY c.full_name;

-- 10. FULL JOIN: усі водії та всі авто (виявлення водіїв без авто / авто без водія)
SELECT d.full_name AS driver, c.brand, c.model, c.plate_number
FROM drivers d
FULL JOIN cars c ON d.driver_id = c.driver_id
ORDER BY d.full_name;

-- 11. INNER JOIN (orders + clients + tariffs) + розрахунок + IN
SELECT o.order_id,
       c.full_name,
       t.name AS tariff,
       o.distance_km,
       t.base_price + o.distance_km * t.price_per_km AS calculated_cost,
       o.total_cost
FROM orders o
JOIN clients c ON o.client_id = c.client_id
JOIN tariffs t ON o.tariff_id = t.tariff_id
WHERE t.name IN ('Standard', 'Comfort')
ORDER BY calculated_cost DESC
LIMIT 5;

-- 12. INNER JOIN (orders + drivers + cars) + BETWEEN + LIKE
SELECT o.order_id, d.full_name AS driver, c.brand, c.model, c.year, o.distance_km
FROM orders o
JOIN drivers d ON o.driver_id = d.driver_id
JOIN cars c    ON c.driver_id = d.driver_id
WHERE c.year BETWEEN 2018 AND 2022
  AND c.plate_number LIKE 'AE%'
ORDER BY c.year DESC, o.order_id;


-- 1) ПЕРЕДАЧА ПАРАМЕТРІВ + ОБРАХУВАННЯ ВИРАЗУ

-- 1.1 Вартість поїздки: base_price + км * price_per_km, зі знижкою (IF / CASE)
DROP FUNCTION IF EXISTS calc_order_cost(INT, NUMERIC);

CREATE FUNCTION calc_order_cost(p_tariff_id INT, p_distance_km NUMERIC)
RETURNS NUMERIC AS $$
DECLARE
    v_base NUMERIC;
    v_km   NUMERIC;
    v_cost NUMERIC;
BEGIN
    IF p_distance_km IS NULL OR p_distance_km <= 0 THEN
        RAISE EXCEPTION 'Відстань має бути > 0, отримано: %', p_distance_km;
    END IF;

    SELECT base_price, price_per_km INTO v_base, v_km
    FROM tariffs WHERE tariff_id = p_tariff_id;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Тариф % не існує', p_tariff_id;
    END IF;

    v_cost := v_base + p_distance_km * v_km;

    v_cost := CASE
                  WHEN p_distance_km >= 30 THEN v_cost * 0.90
                  WHEN p_distance_km >= 15 THEN v_cost * 0.95
                  ELSE v_cost
              END;

    RETURN ROUND(v_cost, 2);
END;
$$ LANGUAGE plpgsql;

-- 1.2 Цикл FOR: сума 1..n
CREATE OR REPLACE FUNCTION fn_sum_n(p_n INT)
RETURNS BIGINT AS $$
DECLARE
	s BIGINT := 0;
BEGIN
	FOR i IN 1..p_n LOOP
		s := s + i;
	END LOOP;
	RETURN s;
END;
$$ LANGUAGE plpgsql;

-- 1.3 Цикл WHILE: факторіал
CREATE OR REPLACE FUNCTION fn_factorial(p_n INT)
RETURNS NUMERIC AS $$
DECLARE
    f NUMERIC := 1;
    i INT := 2;
BEGIN
    IF p_n < 0 THEN
        RAISE EXCEPTION 'n має бути >= 0';
    END IF;
    WHILE i <= p_n LOOP
        f := f * i;
        i := i + 1;
    END LOOP;
    RETURN f;
END;
$$ LANGUAGE plpgsql;

-- 1.4 Процедура: ціна поїздки за всіма тарифами (FOR по запиту + RAISE NOTICE)
CREATE OR REPLACE PROCEDURE print_tariff_prices(p_distance_km NUMERIC)
LANGUAGE plpgsql AS $$
DECLARE
    rec RECORD;
BEGIN
    FOR rec IN SELECT tariff_id, name FROM tariffs ORDER BY tariff_id LOOP
        RAISE NOTICE 'Тариф %: % км = % грн',
            rec.name, p_distance_km, calc_order_cost(rec.tariff_id, p_distance_km);
    END LOOP;
END;
$$;

-- 2) ЗАПИТИ ДО БД + ДОДАВАННЯ ДАНИХ ЧЕРЕЗ ПРОЦЕДУРУ

-- 2.1 Додати клієнта (IF EXISTS — захист від дубліката за телефоном)
CREATE OR REPLACE PROCEDURE add_client(p_full_name VARCHAR, p_phone VARCHAR)
LANGUAGE plpgsql AS $$
BEGIN
    IF EXISTS (SELECT 1 FROM clients WHERE phone = p_phone) THEN
        RAISE NOTICE 'Клієнт з телефоном % вже існує — пропущено', p_phone;
    ELSE
        INSERT INTO clients (full_name, phone) VALUES (p_full_name, p_phone);
        RAISE NOTICE 'Клієнта "%" додано', p_full_name;
    END IF;
END;
$$;
 
-- 2.2 Додати замовлення + оплату (вартість рахується функцією з п.1)
CREATE OR REPLACE PROCEDURE add_order(
    p_client_id   INT,
    p_driver_id   INT,
    p_tariff_id   INT,
    p_pickup      VARCHAR,
    p_dropoff     VARCHAR,
    p_distance_km NUMERIC,
    p_method      VARCHAR DEFAULT 'Картка'
)
LANGUAGE plpgsql AS $$
DECLARE
    v_cost     NUMERIC;
    v_order_id INT;
BEGIN
    IF NOT EXISTS (SELECT 1 FROM clients WHERE client_id = p_client_id) THEN
        RAISE EXCEPTION 'Клієнта % не знайдено', p_client_id;
    END IF;
 
    IF NOT EXISTS (SELECT 1 FROM drivers WHERE driver_id = p_driver_id AND status = 'active') THEN
        RAISE EXCEPTION 'Водія % не знайдено або він неактивний', p_driver_id;
    END IF;
 
    v_cost := calc_order_cost(p_tariff_id, p_distance_km);
 
    INSERT INTO orders (client_id, driver_id, tariff_id, pickup_location,
                        dropoff_location, distance_km, total_cost, status)
    VALUES (p_client_id, p_driver_id, p_tariff_id, p_pickup,
            p_dropoff, p_distance_km, v_cost, 'Completed')
    RETURNING order_id INTO v_order_id;
 
    INSERT INTO payments (order_id, amount, payment_method, status)
    VALUES (v_order_id, v_cost, p_method, 'Completed');
 
    RAISE NOTICE 'Замовлення № % створено, сума % грн', v_order_id, v_cost;
END;
$$;
 
-- 2.3 Запит: замовлення клієнта (функція, що повертає таблицю)
CREATE OR REPLACE FUNCTION get_client_orders(p_client_id INT)
RETURNS TABLE (ord_id INT, tariff_name TEXT, km NUMERIC, cost NUMERIC, ord_status TEXT) AS $$
BEGIN
    RETURN QUERY
    SELECT o.order_id, t.name::TEXT, o.distance_km, o.total_cost, o.status::TEXT
    FROM orders o
    JOIN tariffs t ON t.tariff_id = o.tariff_id
    WHERE o.client_id = p_client_id
    ORDER BY o.order_id;
END;
$$ LANGUAGE plpgsql;
 
-- 2.4 Звіт по водіях (FOR + IF/ELSIF)
CREATE OR REPLACE PROCEDURE driver_report()
LANGUAGE plpgsql AS $$
DECLARE
    rec   RECORD;
    v_lvl TEXT;
BEGIN
    FOR rec IN
        SELECT d.full_name,
               COUNT(o.order_id)                AS cnt,
               COALESCE(SUM(o.total_cost), 0)   AS earned
        FROM drivers d
        LEFT JOIN orders o ON o.driver_id = d.driver_id
        GROUP BY d.full_name
        ORDER BY earned DESC
    LOOP
        IF rec.cnt = 0 THEN
            v_lvl := 'без замовлень';
        ELSIF rec.cnt < 3 THEN
            v_lvl := 'новачок';
        ELSIF rec.cnt < 10 THEN
            v_lvl := 'досвідчений';
        ELSE
            v_lvl := 'топ';
        END IF;
 
        RAISE NOTICE '% | замовлень: % | зароблено: % | рівень: %',
            rec.full_name, rec.cnt, rec.earned, v_lvl;
    END LOOP;
END;
$$;

-- 3) КОПІЮВАННЯ БД 

CREATE OR REPLACE PROCEDURE copy_database(p_target_schema TEXT DEFAULT 'taxi_backup')
LANGUAGE plpgsql AS $$
DECLARE
    t       RECORD;
    v_rows  BIGINT;
BEGIN
    EXECUTE format('DROP SCHEMA IF EXISTS %I CASCADE', p_target_schema);
    EXECUTE format('CREATE SCHEMA %I', p_target_schema);
 
    FOR t IN
        SELECT tablename FROM pg_tables
        WHERE schemaname = 'public'
        ORDER BY tablename
    LOOP
        EXECUTE format('CREATE TABLE %I.%I (LIKE public.%I INCLUDING ALL)',
                       p_target_schema, t.tablename, t.tablename);
        EXECUTE format('INSERT INTO %I.%I SELECT * FROM public.%I',
                       p_target_schema, t.tablename, t.tablename);
        GET DIAGNOSTICS v_rows = ROW_COUNT;
        RAISE NOTICE 'Скопійовано %.%: % рядків', p_target_schema, t.tablename, v_rows;
    END LOOP;
END;
$$;

-- ТЕСТОВІ ВИКЛИКИ
SELECT calc_order_cost(2, 10);          
SELECT calc_order_cost(1, 35);         
SELECT fn_sum_n(10);                   
SELECT fn_factorial(5);              
CALL print_tariff_prices(20);
 
CALL add_client('Петро Іваненко', '+380931234567');
CALL add_client('Петро Іваненко', '+380931234567');   
CALL add_order(3, 1, 3, 'вул. Соборна, 5', 'вул. Яворницького, 20', 12.5, 'Картка');
 
SELECT * FROM get_client_orders(3);
CALL driver_report();
 
CALL copy_database('taxi_backup');
SELECT * FROM taxi_backup.orders;