-- Seed Items
INSERT INTO items (id, name, category) VALUES
(1, 'Milk 4L', 'Dairy'),
(2, 'Dozen Eggs', 'Dairy'),
(3, 'Chicken Breast (1kg)', 'Meat');

-- Seed Stores (Montreal Locations)
INSERT INTO stores (id, name, brand) VALUES
(1, 'Super C - Pierrefonds', 'Super C'),
(2, 'Metro Plus - Pointe-Claire', 'Metro'),
(3, 'IGA - Famille Lalonde', 'IGA');

-- Seed Prices (Super C is cheapest, IGA is priciest)
INSERT INTO prices (item_id, store_id, price) VALUES
(1, 1, 7.25), (1, 2, 7.50), (1, 3, 7.99), -- Milk
(2, 1, 3.99), (2, 2, 4.25), (2, 3, 4.50), -- Eggs
(3, 1, 13.50), (3, 2, 15.99), (3, 3, 17.50); -- Chicken