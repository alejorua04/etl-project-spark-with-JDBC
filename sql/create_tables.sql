CREATE TABLE IF NOT EXISTS stg_users(
    id INT,
    name VARCHAR(255),
    username VARCHAR(255),
    email VARCHAR(255),
    address_street VARCHAR(255),
    address_suite VARCHAR(255),
    address_city VARCHAR(255),
    address_zipcode VARCHAR(255),
    address_geo_lat FLOAT,
    address_geo_lng FLOAT,
    phone VARCHAR(255),
    website VARCHAR(255),
    company_name VARCHAR(255),
    company_catchPhrase VARCHAR(255),
    company_bs VARCHAR(255)
);
CREATE TABLE IF NOT EXISTS users(
    id INT PRIMARY KEY,
    name VARCHAR(255),
    username VARCHAR(255),
    email VARCHAR(255),
    address_street VARCHAR(255),
    address_suite VARCHAR(255),
    address_city VARCHAR(255),
    address_zipcode VARCHAR(255),
    address_geo_lat FLOAT,
    address_geo_lng FLOAT,
    phone VARCHAR(255),
    website VARCHAR(255),
    company_name VARCHAR(255),
    company_catchPhrase VARCHAR(255),
    company_bs VARCHAR(255)
);