-- 建立房間資料表
CREATE TABLE IF NOT EXISTS room (
    room_number VARCHAR(10) PRIMARY KEY,
    room_type VARCHAR(50),
    price_per_night DECIMAL(10, 2),
    max_guests INT
);

-- 建立旅客資料表
CREATE TABLE IF NOT EXISTS guest (
    guest_id SERIAL PRIMARY KEY,
    guest_name VARCHAR(255) NOT NULL,
    contact_info VARCHAR(255)
);

-- 建立訂房資料表
CREATE TABLE IF NOT EXISTS booking (
    booking_id SERIAL PRIMARY KEY,
    guest_id INT REFERENCES guest(guest_id),
    room_number VARCHAR(10) REFERENCES room(room_number),
    check_in_date DATE,
    check_out_date DATE,
    total_price DECIMAL(10, 2),
    booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 新增初始房間資料
INSERT INTO room (room_number, room_type, price_per_night, max_guests)
VALUES
    ('101', 'Single Room', 1000, 2),
    ('102', 'Double Room', 2000, 3),
    ('103', 'Deluxe Room', 5000, 5)
ON CONFLICT (room_number) DO NOTHING;