TRUNCATE TABLE users;
INSERT INTO users(
    id,
    name,
    username,
    email,
    address_street,
    address_suite ,
    address_city,
    address_zipcode,
    address_geo_lat,
    address_geo_lng,
    phone,
    website,
    company_name,
    company_catchPhrase,
    company_bs
)
SELECT
    id,
    name,
    username,
    email,
    address_street,
    address_suite ,
    address_city,
    address_zipcode,
    address_geo_lat,
    address_geo_lng,
    phone,
    website,
    company_name,
    company_catchPhrase,
    company_bs
FROM stg_users;