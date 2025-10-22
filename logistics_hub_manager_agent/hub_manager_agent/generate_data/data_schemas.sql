/** Shipment Data **/

CREATE TABLE rcg_employee_assistant.bronze.hub_shipments (
    shipment_id STRING,
    hub_id STRING,
    carrier_id STRING,
    employee_id STRING,
    shipment_time TIMESTAMP,
    total_weight DOUBLE,
    shipment_status STRING,
    packages ARRAY<STRUCT<package_id: STRING, quantity: INT, weight: DOUBLE, dimensions: STRING>>,
    CONSTRAINT pk_shipment PRIMARY KEY (shipment_id)
) USING DELTA;


CREATE TABLE rcg_employee_assistant.silver.fct_shipments (
    shipment_id STRING,
    hub_id STRING,
    carrier_id STRING,
    employee_id STRING,
    shipment_time TIMESTAMP,
    total_weight DOUBLE,
    shipment_status STRING,
    CONSTRAINT pk_fct_shipment PRIMARY KEY (shipment_id)
) USING DELTA;

CREATE TABLE rcg_employee_assistant.silver.fct_shipment_packages (
    shipment_id STRING,
    package_id STRING,
    quantity INT,
    weight DOUBLE,
    dimensions STRING,
    CONSTRAINT fk_shipment FOREIGN KEY (shipment_id) REFERENCES rcg_employee_assistant.silver.fct_shipments(shipment_id)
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
    hub_id STRING,
    shift_date DATE,
    shift_start_time TIMESTAMP,
    shift_end_time TIMESTAMP,
    CONSTRAINT pk_employee_schedule PRIMARY KEY (employee_id, hub_id, shift_date, shift_start_time),
    CONSTRAINT fk_employee_schedule FOREIGN KEY (employee_id) REFERENCES rcg_employee_assistant.silver.dim_employees(employee_id)
) USING DELTA;


CREATE TABLE rcg_employee_assistant.silver.fct_employee_time_tracking (
    employee_id STRING,
    clock_in_time TIMESTAMP,
    clock_out_time TIMESTAMP,
    CONSTRAINT pk_employee_time_tracking PRIMARY KEY (employee_id, clock_in_time),
    CONSTRAINT fk_employee_time_tracking FOREIGN KEY (employee_id) REFERENCES rcg_employee_assistant.silver.dim_employees(employee_id)
) USING DELTA;

/** Delivery Data **/
CREATE TABLE rcg_employee_assistant.silver.fct_deliveries (
    hub_id STRING,
    delivery_time TIMESTAMP,
    total_packages INT,
    CONSTRAINT pk_deliveries PRIMARY KEY (hub_id, delivery_time)
) USING DELTA;



/** Hub Data **/
CREATE TABLE rcg_employee_assistant.silver.dim_hubs (
    hub_id STRING,
    hub_name STRING,
    hub_address STRING,
    hub_city STRING,
    hub_state STRING,
    hub_zipcode STRING,
    hub_country STRING,
    region_id STRING,
    hub_phone STRING,
    hub_email STRING,
    hub_manager_id STRING,
    opening_date DATE,
    hub_area_sqft DOUBLE,
    is_24_hour_operation BOOLEAN,
    latitude DOUBLE,
    longitude DOUBLE,
    CONSTRAINT pk_hub PRIMARY KEY (hub_id),
    CONSTRAINT fk_region FOREIGN KEY (region_id) REFERENCES rcg_employee_assistant.silver.dim_regions(region_id)
) USING DELTA;


CREATE TABLE rcg_employee_assistant.silver.dim_regions (
    region_id STRING,
    region_name STRING,
    region_description STRING,
    states ARRAY<STRING>,
    CONSTRAINT pk_region PRIMARY KEY (region_id)
) USING DELTA;


/** Package Type Data **/
CREATE TABLE rcg_employee_assistant.silver.dim_package_types (
    package_type_id STRING,
    package_name STRING,
    category STRING,
    subcategory STRING,
    standard_weight DOUBLE,
    unit_of_measure STRING,
    dimensions STRING,
    carrier_id STRING,
    carrier_name STRING,
    is_fragile BOOLEAN,
    max_transit_days INT,
    description STRING,
    CONSTRAINT pk_package_type PRIMARY KEY (package_type_id)
) USING DELTA;

/** Carrier Data **/
CREATE TABLE rcg_employee_assistant.silver.dim_carriers (
    carrier_id STRING,
    carrier_name STRING,
    carrier_email STRING,
    carrier_phone STRING,
    CONSTRAINT pk_carrier PRIMARY KEY (carrier_id)
) USING DELTA;

/** Package Inventory Data **/
CREATE TABLE rcg_employee_assistant.silver.fct_package_inventory (
    hub_id STRING,
    package_type_id STRING,
    quantity INT,
    CONSTRAINT pk_package_inventory PRIMARY KEY (hub_id, package_type_id),
    CONSTRAINT fk_inventory_hub FOREIGN KEY (hub_id) REFERENCES rcg_employee_assistant.silver.dim_hubs(hub_id),
    CONSTRAINT fk_inventory_package FOREIGN KEY (package_type_id) REFERENCES rcg_employee_assistant.silver.dim_package_types(package_type_id)
) USING DELTA;


/** Hub Manager Assignment **/
CREATE TABLE rcg_employee_assistant.silver.fct_hub_manager_assignment (
    hub_id STRING,
    manager_id STRING,
    CONSTRAINT pk_hub_manager_assignment PRIMARY KEY (hub_id),
    CONSTRAINT fk_hub_manager FOREIGN KEY (hub_id) REFERENCES rcg_employee_assistant.silver.dim_hubs(hub_id)
) USING DELTA;

/** Hub Metrics **/
CREATE TABLE rcg_employee_assistant.silver.fct_hub_metrics (
    hub_id STRING,
    date DATE,
    number_of_employees INT,
    daily_throughput INT,
    CONSTRAINT pk_hub_metrics PRIMARY KEY (hub_id, date),
    CONSTRAINT fk_hub_metrics FOREIGN KEY (hub_id) REFERENCES rcg_employee_assistant.silver.dim_hubs(hub_id)
) USING DELTA;


/** Recipient Data **/ 
CREATE TABLE rcg_employee_assistant.silver.dim_recipients (
    recipient_id STRING,
    recipient_name STRING,
    recipient_email STRING,
    recipient_phone STRING,
    CONSTRAINT pk_recipient PRIMARY KEY (recipient_id)
) USING DELTA;
