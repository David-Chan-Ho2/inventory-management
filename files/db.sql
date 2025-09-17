-- Initialize database and its tables
-- Authors: David Ho, Chris Enriquez Jimenez, Oliver Morris

-- Create inventory table
CREATE TABLE IF NOT EXISTS `inventory` (
    -- Inventory id
    inventory_id INT PRIMARY KEY AUTO_INCREMENT,
    -- Product code
    product_code VARCHAR(255) NOT NULL UNIQUE,
    -- Supplier name
    supplier_name VARCHAR(255) NOT NULL,
    -- Unit price of product
    unit_price DECIMAL(10,2) NOT NULL,
    -- Cost of product
    cost DECIMAL(10,2) NOT NULL,
    -- Quantity Available
    quantity_available INT
);

-- Create customer table
CREATE TABLE IF NOT EXISTS `customer` (
    -- Customer id
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    -- Customer name
    customer_name VARCHAR(255) NOT NULL,
    -- Customer email
    email VARCHAR(255) NOT NULL UNIQUE,
    -- Phone number of customer
    phone VARCHAR(255) NOT NULL,
    -- Street of Address
    address_1 VARCHAR(255) NOT NULL,
    -- Unit number, apartment number etc...
    address_2 VARCHAR(255),
    -- City of address
    city VARCHAR(255) NOT NULL,
    -- State of address
    state VARCHAR(2) NOT NULL,
    -- Postal code of address
    postal_code VARCHAR(5) NOT NULL
);

-- Create orders table
-- Named orders instead of order because order is a reserved name!
CREATE TABLE IF NOT EXISTS `orders` (
    -- Order id
    orders_id INT PRIMARY KEY AUTO_INCREMENT,
    -- Customer id
    customer_id INT,
    -- Shipping status of orders
    status VARCHAR(255) NOT NULL,
    -- Date ordered
    date_ordered DATE,
    -- Products
    products VARCHAR(255),
    -- Total price of orders
    price DECIMAL(10, 2) NOT NULL,
    -- Quantity of orders
    quantity INT,
    -- Foreign key of customer id
    FOREIGN KEY (customer_id) REFERENCES customer (customer_id) ON DELETE SET NULL
);

-- Create OrderItem table
CREATE TABLE IF NOT EXISTS `orderitem` (
    -- OrderItem id
    orderitem_id INT PRIMARY KEY AUTO_INCREMENT,
    -- Order id
    orders_id INT,
    -- inventory id
    inventory_id INT,
    -- Subtotal of order item
    subtotal DECIMAL(10, 2) NOT NULL,
    -- Quantity of order item
    quantity INT,
    -- Foreign key of orders id
    FOREIGN KEY (orders_id) REFERENCES orders (orders_id) ON DELETE SET NULL,
    -- Foreign key of inventory id
    FOREIGN KEY (inventory_id) REFERENCES inventory (inventory_id) ON DELETE SET NULL
)