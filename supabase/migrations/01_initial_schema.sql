-- 1. Enable PostGIS (for distance calculations later)
CREATE EXTENSION IF NOT EXISTS postgis;

-- 2. Create the Stores table
CREATE TABLE stores (
    store_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    brand VARCHAR(50), -- e.g., 'Super C', 'Metro', 'IGA'
    location GEOGRAPHY(POINT) -- For coordinates
);

-- 3. Create the Items table
CREATE TABLE items (
    item_id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    category VARCHAR(100)
);

-- 4. Create the Prices table
CREATE TABLE prices (
    price_id SERIAL PRIMARY KEY,
    item_id INTEGER REFERENCES items(item_id) ON DELETE CASCADE,
    store_id INTEGER REFERENCES stores(store_id) ON DELETE CASCADE,
    price DECIMAL(10, 2) NOT NULL,
    last_updated TIMESTAMP DEFAULT NOW()
);