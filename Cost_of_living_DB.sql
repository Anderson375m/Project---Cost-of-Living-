CREATE TABLE city_costs (
    city_id INT,
    city_name TEXT,
    country_name TEXT,
    item_name TEXT,
    price NUMERIC,
    currency TEXT
);

ALTER TABLE city_costs
ADD COLUMN state_name VARCHAR(100),
ADD COLUMN region_name VARCHAR(50),
ADD COLUMN service_segment VARCHAR(100);

ALTER TABLE city_costs
ADD COLUMN per_person VARCHAR(100);

UPDATE city_costs SET item_name = TRIM(item_name);

ALTER TABLE city_costs
RENAME COLUMN per_person TO cost_per_person;

ALTER TABLE city_costs
ADD COLUMN consumption_factor NUMERIC(10,2);

ALTER TABLE city_costs
ALTER COLUMN cost_per_person TYPE NUMERIC (10,2)
USING cost_per_person::NUMERIC;

ALTER TABLE city_costs
ADD COLUMN States_flags text;

UPDATE city_costs SET cost_per_person=6563 where item_name='Price per square meter to Buy Apartment in City Center' and city_name='Campo Grande'

select * from city_costs order by city_name asc;