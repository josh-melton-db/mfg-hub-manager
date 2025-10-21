/** Transaction Data **/

CREATE TABLE rcg_employee_assistant.bronze.store_transactions (
    transaction_id STRING,
    store_id STRING,
    customer_id STRING,
    employee_id STRING,
    transaction_time TIMESTAMP,
    total_amount DOUBLE,
    transaction_status STRING,
    line_items ARRAY<STRUCT<product_id: STRING, quantity: INT, unit_price: DOUBLE, total_price: DOUBLE>>,
    CONSTRAINT pk_transaction PRIMARY KEY (transaction_id)
) USING DELTA;


CREATE TABLE rcg_employee_assistant.silver.fct_transactions (
    transaction_id STRING,
    store_id STRING,
    customer_id STRING,
    employee_id STRING,
    transaction_time TIMESTAMP,
    total_amount DOUBLE,
    transaction_status STRING,
    CONSTRAINT pk_fct_transaction PRIMARY KEY (transaction_id)
) USING DELTA;

CREATE TABLE rcg_employee_assistant.silver.fct_transactions_line_items (
    transaction_id STRING,
    product_id STRING,
    quantity_sold INT,
    unit_price DOUBLE,
    total_price DOUBLE,
    CONSTRAINT fk_transaction FOREIGN KEY (transaction_id) REFERENCES rcg_employee_assistant.silver.fct_transactions(transaction_id)
) USING DELTA;



/** Employee Data **/
CREATE TABLE rcg_employee_assistant.silver.dim_employees (
    employee_id STRING,
    employee_name STRING,
    employee_email STRING,
    employee_phone STRING,
    role_id STRING,
    role_name STRING,
    department STRING,
    hire_date DATE,
    CONSTRAINT pk_employee PRIMARY KEY (employee_id)
) USING DELTA;

CREATE TABLE rcg_employee_assistant.silver.dim_roles (
    role_id STRING,
    role_name STRING,
    role_description STRING,
    department STRING,
    CONSTRAINT pk_role PRIMARY KEY (role_id)
) USING DELTA;

CREATE TABLE rcg_employee_assistant.silver.fct_employee_compensation (
    employee_id STRING,
    base_salary DOUBLE,
    hourly_rate DOUBLE,
    bonus DOUBLE,
    commission_rate DOUBLE,
    effective_date DATE,
    CONSTRAINT pk_employee_compensation PRIMARY KEY (employee_id, effective_date),
    CONSTRAINT fk_employee FOREIGN KEY (employee_id) REFERENCES rcg_employee_assistant.silver.dim_employees(employee_id)
) USING DELTA;

CREATE TABLE rcg_employee_assistant.silver.fct_employee_schedule (
    employee_id STRING,
    store_id STRING,
    shift_date DATE,
    shift_start_time TIMESTAMP,
    shift_end_time TIMESTAMP,
    CONSTRAINT pk_employee_schedule PRIMARY KEY (employee_id, store_id, shift_date, shift_start_time),
    CONSTRAINT fk_employee_schedule FOREIGN KEY (employee_id) REFERENCES rcg_employee_assistant.silver.dim_employees(employee_id)
) USING DELTA;


CREATE TABLE rcg_employee_assistant.silver.fct_employee_time_tracking (
    employee_id STRING,
    clock_in_time TIMESTAMP,
    clock_out_time TIMESTAMP,
    CONSTRAINT pk_employee_time_tracking PRIMARY KEY (employee_id, clock_in_time),
    CONSTRAINT fk_employee_time_tracking FOREIGN KEY (employee_id) REFERENCES rcg_employee_assistant.silver.dim_employees(employee_id)
) USING DELTA;

/** Sales Data **/
CREATE TABLE rcg_employee_assistant.silver.fct_sales (
    store_id STRING,
    transaction_time TIMESTAMP,
    total_amount DOUBLE,
    CONSTRAINT pk_sales PRIMARY KEY (store_id, transaction_time)
) USING DELTA;



/** Store Data **/
CREATE TABLE rcg_employee_assistant.silver.dim_stores (
    store_id STRING,
    store_name STRING,
    store_address STRING,
    store_city STRING,
    store_state STRING,
    store_zipcode STRING,
    store_country STRING,
    region_id STRING,
    store_phone STRING,
    store_email STRING,
    store_manager_id STRING,
    opening_date DATE,
    store_area_sqft DOUBLE,
    is_open_24_hours BOOLEAN,
    latitude DOUBLE,
    longitude DOUBLE,
    CONSTRAINT pk_store PRIMARY KEY (store_id),
    CONSTRAINT fk_region FOREIGN KEY (region_id) REFERENCES rcg_employee_assistant.silver.dim_regions(region_id)
) USING DELTA;


CREATE TABLE rcg_employee_assistant.silver.dim_regions (
    region_id STRING,
    region_name STRING,
    region_description STRING,
    states ARRAY<STRING>,
    CONSTRAINT pk_region PRIMARY KEY (region_id)
) USING DELTA;


/** Product Data **/
CREATE TABLE rcg_employee_assistant.silver.dim_products (
    product_id STRING,
    product_name STRING,
    category STRING,
    subcategory STRING,
    brand STRING,
    price DOUBLE,
    unit_of_measure STRING,
    package_size STRING,
    supplier_id STRING,
    supplier_name STRING,
    is_perishable BOOLEAN,
    shelf_life_days INT,
    description STRING,
    CONSTRAINT pk_product PRIMARY KEY (product_id)
) USING DELTA;

/** Supplier Data **/
CREATE TABLE rcg_employee_assistant.silver.dim_suppliers (
    supplier_id STRING,
    supplier_name STRING,
    supplier_email STRING,
    supplier_phone STRING,
    CONSTRAINT pk_supplier PRIMARY KEY (supplier_id)
) USING DELTA;

/** Inventory Data **/
CREATE TABLE rcg_employee_assistant.silver.fct_inventory (
    store_id STRING,
    product_id STRING,
    quantity INT,
    CONSTRAINT pk_inventory PRIMARY KEY (store_id, product_id),
    CONSTRAINT fk_inventory_store FOREIGN KEY (store_id) REFERENCES rcg_employee_assistant.silver.dim_stores(store_id),
    CONSTRAINT fk_inventory_product FOREIGN KEY (product_id) REFERENCES rcg_employee_assistant.silver.dim_products(product_id)
) USING DELTA;


/** Store Manager Assignment **/
CREATE TABLE rcg_employee_assistant.silver.fct_store_manager_assignment (
    store_id STRING,
    manager_id STRING,
    CONSTRAINT pk_store_manager_assignment PRIMARY KEY (store_id),
    CONSTRAINT fk_store_manager FOREIGN KEY (store_id) REFERENCES rcg_employee_assistant.silver.dim_stores(store_id)
) USING DELTA;

/** Store Metrics **/
CREATE TABLE rcg_employee_assistant.silver.fct_store_metrics (
    store_id STRING,
    date DATE,
    number_of_employees INT,
    daily_revenue DOUBLE,
    CONSTRAINT pk_store_metrics PRIMARY KEY (store_id, date),
    CONSTRAINT fk_store_metrics FOREIGN KEY (store_id) REFERENCES rcg_employee_assistant.silver.dim_stores(store_id)
) USING DELTA;


/** Customer Data **/ 
CREATE TABLE rcg_employee_assistant.silver.dim_customers (
    customer_id STRING,
    customer_name STRING,
    customer_email STRING,
    customer_phone STRING,
    CONSTRAINT pk_customer PRIMARY KEY (customer_id)
) USING DELTA;
