# Databricks notebook source
import os
import shutil
import json
import random
from datetime import datetime, timedelta
import time
from pyspark.sql.types import StructType, StructField, StringType, ArrayType, DateType, DoubleType, BooleanType, IntegerType

# Constants
NUM_EMPLOYEES = 200000
HIRE_DATE_RANGE_DAYS = 1825  # 5 years
NUM_PRODUCTS = 20000

# Create widgets for catalog and schema
dbutils.widgets.text("catalog_name", "rcg_employee_assistant", "Catalog Name")
dbutils.widgets.text("bronze_schema", "bronze", "Bronze Schema Name")
dbutils.widgets.text("silver_schema", "silver", "Silver Schema Name")
dbutils.widgets.text("volume_name", "store_transactions_raw", "Volume Name")

# Retrieve the widget values
catalog_name = dbutils.widgets.get("catalog_name")
bronze_schema = dbutils.widgets.get("bronze_schema")
silver_schema = dbutils.widgets.get("silver_schema")
volume_name = dbutils.widgets.get("volume_name")

# COMMAND ----------

# Define the schema for the dim_roles table
ROLE_SCHEMA = StructType([
    StructField("role_id", StringType(), False),
    StructField("role_name", StringType(), False),
    StructField("role_description", StringType(), True),
    StructField("department", StringType(), True)
])


# Function to generate roles
def generate_roles():    
    # Create a DataFrame from the roles list
    roles_df = spark.createDataFrame(ROLES_DEPARTMENTS, schema=ROLE_SCHEMA)
    
    # Write the DataFrame to the dim_roles table
    roles_df.write.format("delta").mode("overwrite").saveAsTable(f"{catalog_name}.{silver_schema}.dim_roles")

# Generate and insert roles
generate_roles()


# COMMAND ----------

# Define the schema for the dim_regions table
REGION_SCHEMA = StructType([
    StructField("region_id", StringType(), False),
    StructField("region_name", StringType(), False),
    StructField("region_description", StringType(), True),
    StructField("states", ArrayType(StringType()), True)
])

REGIONS = [
        {
            "region_id": "1",
            "region_name": "Northeast",
            "region_description": "Covers the northeastern United States, including major urban centers like New York City and Boston. Known for its historical significance and dense population.",
            "states": ["Connecticut", "Maine", "Massachusetts", "New Hampshire", "New Jersey", "New York", "Pennsylvania", "Rhode Island", "Vermont"]
        },
        {
            "region_id": "2",
            "region_name": "Mid-Atlantic",
            "region_description": "Encompasses the central eastern coast, including Washington D.C. and Baltimore. Features a mix of urban and suburban areas with diverse economies.",
            "states": ["Delaware", "Maryland", "Virginia", "West Virginia"]
        },
        {
            "region_id": "3",
            "region_name": "Southeast",
            "region_description": "Spans the southeastern U.S., known for its warm climate and cultural heritage. Includes major cities like Miami and Atlanta.",
            "states": ["Alabama", "Florida", "Georgia", "Kentucky", "Mississippi", "North Carolina", "South Carolina", "Tennessee"]
        },
        {
            "region_id": "4",
            "region_name": "Midwest",
            "region_description": "Covers the central U.S., often referred to as the 'Heartland'. Known for its agricultural output and cities like Chicago and Detroit.",
            "states": ["Illinois", "Indiana", "Iowa", "Michigan", "Minnesota", "Missouri", "Ohio", "Wisconsin"]
        },
        {
            "region_id": "5",
            "region_name": "Southwest",
            "region_description": "Includes the southwestern states, characterized by deserts and a diverse cultural landscape. Major cities include Houston and Phoenix.",
            "states": ["Arizona", "New Mexico", "Oklahoma", "Texas"]
        },
        {
            "region_id": "6",
            "region_name": "West",
            "region_description": "Covers the western U.S., known for its tech industry and varied landscapes. Includes California and the Pacific Northwest.",
            "states": ["California", "Nevada"]
        },
        {
            "region_id": "7",
            "region_name": "Northwest",
            "region_description": "Encompasses the northwestern U.S., rich in natural resources and home to cities like Seattle and Portland.",
            "states": ["Idaho", "Montana", "Oregon", "Washington"]
        },
        {
            "region_id": "8",
            "region_name": "Mountain",
            "region_description": "Covers the mountainous states, known for outdoor recreation and tourism. Includes Colorado and Utah.",
            "states": ["Colorado", "Utah", "Wyoming"]
        },
        {
            "region_id": "9",
            "region_name": "Great Plains",
            "region_description": "Spans the central flatlands, known for agriculture and rural communities. Includes states like Kansas and Nebraska.",
            "states": ["Kansas", "Nebraska", "North Dakota", "South Dakota"]
        },
        {
            "region_id": "10",
            "region_name": "Alaska and Hawaii",
            "region_description": "Covers the non-contiguous states, known for unique climates and natural beauty. Includes Alaska and Hawaii.",
            "states": ["Alaska", "Hawaii"]
        }
    ]

# Function to generate regions
def generate_regions():
    
    
    # Create a DataFrame from the regions list
    regions_df = spark.createDataFrame(REGIONS, schema=REGION_SCHEMA)
    
    # Write the DataFrame to the dim_regions table
    regions_df.write.format("delta").mode("overwrite").saveAsTable(f"{catalog_name}.{silver_schema}.dim_regions")

# Generate and insert regions
generate_regions()

# COMMAND ----------

# Define the schema for the dim_employees table
EMPLOYEE_SCHEMA = StructType([
    StructField("employee_id", StringType(), False),
    StructField("employee_name", StringType(), False),
    StructField("employee_email", StringType(), True),
    StructField("employee_phone", StringType(), True),
    StructField("role_id", StringType(), True),
    StructField("role_name", StringType(), True),
    StructField("hire_date", DateType(), True),
    StructField("department", StringType(), True)
])

# Roles and departments with descriptions and expected tenure
ROLES_DEPARTMENTS = [
    {"role_id": "1", "role_name": "Cashier", "role_description": "Handles customer transactions", "department": "Front End", "expected_tenure": 1},
    {"role_id": "2", "role_name": "Customer Service Representative", "role_description": "Assists customers with inquiries", "department": "Front End", "expected_tenure": 2},
    {"role_id": "3", "role_name": "Cart Attendant", "role_description": "Collects and organizes shopping carts", "department": "Front End", "expected_tenure": 1},
    {"role_id": "4", "role_name": "Store Manager", "role_description": "Oversees store operations", "department": "Management", "expected_tenure": 5},
    {"role_id": "5", "role_name": "Assistant Manager", "role_description": "Assists the store manager in daily operations", "department": "Management", "expected_tenure": 3},
    {"role_id": "6", "role_name": "Department Lead", "role_description": "Leads a specific department", "department": "Management", "expected_tenure": 4},
    {"role_id": "7", "role_name": "Stocker", "role_description": "Stocks shelves and maintains inventory", "department": "Inventory", "expected_tenure": 2},
    {"role_id": "8", "role_name": "Night Stocker", "role_description": "Stocks shelves during night shifts", "department": "Inventory", "expected_tenure": 2},
    {"role_id": "9", "role_name": "Receiving Clerk", "role_description": "Manages incoming shipments and inventory", "department": "Inventory", "expected_tenure": 3},
    {"role_id": "10", "role_name": "Bakery Clerk", "role_description": "Prepares and sells bakery items", "department": "Bakery", "expected_tenure": 2},
    {"role_id": "11", "role_name": "Deli Clerk", "role_description": "Prepares and sells deli items", "department": "Deli", "expected_tenure": 2},
    {"role_id": "12", "role_name": "Meat Cutter", "role_description": "Cuts and packages meat products", "department": "Meat", "expected_tenure": 3},
    {"role_id": "13", "role_name": "Seafood Clerk", "role_description": "Prepares and sells seafood items", "department": "Seafood", "expected_tenure": 2},
    {"role_id": "14", "role_name": "Produce Clerk", "role_description": "Maintains produce section", "department": "Produce", "expected_tenure": 2},
    {"role_id": "15", "role_name": "Floral Clerk", "role_description": "Arranges and sells floral products", "department": "Floral", "expected_tenure": 2},
    {"role_id": "16", "role_name": "Cheese Specialist", "role_description": "Advises customers on cheese selections", "department": "Deli", "expected_tenure": 3},
    {"role_id": "17", "role_name": "Wine Steward", "role_description": "Advises customers on wine selections", "department": "Wine & Spirits", "expected_tenure": 3},
    {"role_id": "18", "role_name": "Pharmacist", "role_description": "Dispenses medications and advises customers", "department": "Pharmacy", "expected_tenure": 5},
    {"role_id": "19", "role_name": "Pharmacy Technician", "role_description": "Assists pharmacists in dispensing medications", "department": "Pharmacy", "expected_tenure": 3},
    {"role_id": "20", "role_name": "Security Guard", "role_description": "Ensures safety and security of the store", "department": "Security", "expected_tenure": 3},
    {"role_id": "21", "role_name": "Loss Prevention Specialist", "role_description": "Prevents theft and fraud", "department": "Security", "expected_tenure": 3},
    {"role_id": "22", "role_name": "Janitor", "role_description": "Maintains cleanliness of the store", "department": "Maintenance", "expected_tenure": 2},
    {"role_id": "23", "role_name": "Barista", "role_description": "Prepares and serves coffee and beverages", "department": "Cafe", "expected_tenure": 2},
    {"role_id": "24", "role_name": "Dietitian", "role_description": "Provides nutritional advice and services", "department": "Health & Wellness", "expected_tenure": 4},
    {"role_id": "25", "role_name": "IT Support Specialist", "role_description": "Maintains store technology and systems", "department": "IT", "expected_tenure": 3},
    {"role_id": "26", "role_name": "HR Coordinator", "role_description": "Handles human resources tasks and employee relations", "department": "Human Resources", "expected_tenure": 3},
    {"role_id": "27", "role_name": "Marketing Specialist", "role_description": "Develops and implements marketing strategies", "department": "Marketing", "expected_tenure": 3},
    {"role_id": "28", "role_name": "Cash Office Clerk", "role_description": "Manages cash transactions and reconciliations", "department": "Finance", "expected_tenure": 3}
]

# Weights for role distribution based on expected tenure and prevalence
ROLE_WEIGHTS = [20, 10, 5, 2, 2, 5, 15, 5, 3, 5, 5, 3, 3, 5, 2, 1, 1, 1, 2, 2, 1, 1, 2, 1, 1, 1, 1, 1]

# Example lists of first and last names
FIRST_NAMES = [
    "John", "Jane", "Alex", "Emily", "Chris", "Katie", "Michael", "Sarah", "David", "Laura",
    "James", "Linda", "Robert", "Patricia", "Charles", "Jennifer", "Joseph", "Mary", "Thomas", "Jessica",
    "Daniel", "Karen", "Matthew", "Nancy", "Anthony", "Lisa", "Mark", "Betty", "Paul", "Sandra",
    "Steven", "Ashley", "Andrew", "Kimberly", "Kenneth", "Donna", "Joshua", "Carol", "Kevin", "Michelle",
    "Brian", "Amanda", "George", "Melissa", "Edward", "Deborah", "Ronald", "Stephanie", "Timothy", "Rebecca",
    "Jason", "Sharon", "Jeffrey", "Laura", "Ryan", "Cynthia", "Jacob", "Kathleen", "Gary", "Amy",
    "Nicholas", "Shirley", "Eric", "Angela", "Jonathan", "Helen", "Stephen", "Anna", "Larry", "Brenda",
    "Justin", "Pamela", "Scott", "Nicole", "Brandon", "Samantha", "Benjamin", "Katherine", "Samuel", "Christine",
    "Gregory", "Debra", "Frank", "Rachel", "Alexander", "Catherine", "Raymond", "Carolyn", "Patrick", "Janet",
    "Jack", "Ruth", "Dennis", "Maria", "Jerry", "Heather", "Tyler", "Diane", "Aaron", "Virginia"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
    "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
    "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson",
    "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Carter", "Roberts",
    "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker", "Cruz", "Edwards", "Collins", "Reyes",
    "Stewart", "Morris", "Morales", "Murphy", "Cook", "Rogers", "Gutierrez", "Ortiz", "Morgan", "Cooper",
    "Peterson", "Bailey", "Reed", "Kelly", "Howard", "Ramos", "Kim", "Cox", "Ward", "Richardson",
    "Watson", "Brooks", "Chavez", "Wood", "James", "Bennett", "Gray", "Mendoza", "Ruiz", "Hughes",
    "Price", "Alvarez", "Castillo", "Sanders", "Patel", "Myers", "Long", "Ross", "Foster", "Jimenez"
]
def generate_employee_id(counter):
    return str(counter)

def generate_employee_name():
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)
    return f"{first_name} {last_name}"

def generate_employee_email(employee_name):
    return f"{employee_name.replace(' ', '.').lower()}@example.com"

def generate_employee_phone():
    return f"({random.randint(100, 999)}) {random.randint(100, 999)}-{random.randint(1000, 9999)}"

def select_role():
    return random.choices(ROLES_DEPARTMENTS, weights=ROLE_WEIGHTS, k=1)[0]

def generate_hire_date(expected_tenure):
    # Adjust the triangular distribution to favor more recent hires for roles with shorter expected tenure
    peak_days_ago = HIRE_DATE_RANGE_DAYS - (expected_tenure * 365)
    days_ago = int(random.triangular(0, HIRE_DATE_RANGE_DAYS, peak_days_ago))
    return datetime.now() - timedelta(days=days_ago)

def create_employee_record(counter):
    role = select_role()
    employee_name = generate_employee_name()
    return {
        "employee_id": generate_employee_id(counter),
        "employee_name": employee_name,
        "employee_email": generate_employee_email(employee_name),
        "employee_phone": generate_employee_phone(),
        "role_id": role["role_id"],
        "role_name": role["role_name"],
        "hire_date": generate_hire_date(role["expected_tenure"]),
        "department": role["department"]
    }

def generate_employees(num_employees=NUM_EMPLOYEES):
    employees = [create_employee_record(i) for i in range(1, num_employees + 1)]
    employees_df = spark.createDataFrame(employees, schema=EMPLOYEE_SCHEMA)
    employees_df.write.format("delta").mode("overwrite").saveAsTable(f"{catalog_name}.{silver_schema}.dim_employees")

# Generate and insert employees
generate_employees()


# COMMAND ----------

# Simulate store transaction data
def generate_transaction_data(start_time, end_time):
    # Generate random transaction data
    transaction_id = random.randint(100000, 999999)
    store_id = random.randint(1, 10)
    employee_id = random.randint(1, 50)
    customer_id = random.randint(1, 100)
    total_amount = round(random.uniform(10, 500), 2)
    
    # Generate line items for the transaction
    line_items = []
    for _ in range(random.randint(1, 5)):  # Random number of items per transaction
        product_id = random.randint(1000, 9999)
        quantity_sold = random.randint(1, 10)
        unit_price = round(random.uniform(5, 100), 2)
        total_price = round(quantity_sold * unit_price, 2)
        
        line_items.append({
            "product_id": product_id,
            "quantity_sold": quantity_sold,
            "unit_price": unit_price,
            "total_price": total_price
        })
    
    # Determine transaction status
    status_prob = random.random()
    if status_prob < 0.01:
        transaction_status = "canceled"
    elif status_prob < 0.03:
        transaction_status = "refunded"
    else:
        transaction_status = "completed"
    
    # Create the transaction record
    transaction_record = {
        "transaction_id": transaction_id,
        "store_id": store_id,
        "employee_id": employee_id,
        "customer_id": customer_id,
        "transaction_time": (start_time + (end_time - start_time) * random.random()).strftime("%Y-%m-%d %H:%M:%S"),
        "total_amount": total_amount,
        "line_items": line_items,
        "transaction_status": transaction_status
    }
    
    return transaction_record

# Function to write JSON data to Databricks volume
def write_json_to_volume(data, file_name, output_path):
    file_path = os.path.join(output_path, file_name)
    
    with open(file_path, 'w') as f:
        json.dump(data, f)

# Simulate writing new transaction data every specified interval
def simulate_transactions(output_path, interval_seconds):
    while True:
        # Generate between 1 and 5 transactions
        num_transactions = random.randint(1, 5)
        current_time = datetime.now()
        start_time = current_time - timedelta(seconds=interval_seconds)
        transactions = [generate_transaction_data(start_time, current_time) for _ in range(num_transactions)]
        
        # Create a unique filename using the current timestamp (indicating when the file is written)
        timestamp_str = current_time.strftime("%Y%m%d_%H%M%S")
        file_name = f"transactions_{timestamp_str}.json"
        
        # Write all transactions into a single JSON file
        write_json_to_volume(transactions, file_name, output_path)
        
        print(f"Written {num_transactions} transactions to: {file_name}")
        
        # Wait for the specified interval before generating the next batch of transactions
        time.sleep(interval_seconds)  # Sleep for the specified interval


# COMMAND ----------

# MAGIC %sql
# MAGIC -- If the volume does not exist, create it
# MAGIC CREATE VOLUME IF NOT EXISTS ${catalog_name}.${bronze_schema_name}.${volume_name}

# COMMAND ----------

# Define the path where the JSON files will be written (Databricks volume path)
volume_output_path = f"/Volumes/{catalog_name}/{bronze_schema_name}/{volume_name}"
# Example usage: simulate transactions every 300 seconds (5 minutes)
simulate_transactions(output_path=volume_output_path, interval_seconds=60)

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Ensure transaction_id is not nullable in rcg_employee_assistant.bronze.store_transactions
# MAGIC ALTER TABLE rcg_employee_assistant.bronze.store_transactions
# MAGIC ALTER COLUMN transaction_id SET NOT NULL;
# MAGIC
# MAGIC -- Ensure transaction_id is not nullable in rcg_employee_assistant.silver.fct_transactions
# MAGIC ALTER TABLE rcg_employee_assistant.silver.fct_transactions
# MAGIC ALTER COLUMN transaction_id SET NOT NULL;
# MAGIC
# MAGIC -- Drop existing primary key constraint if it exists
# MAGIC ALTER TABLE rcg_employee_assistant.bronze.store_transactions
# MAGIC DROP CONSTRAINT IF EXISTS pk_store_transactions;
# MAGIC
# MAGIC -- Define primary and foreign keys for rcg_employee_assistant.bronze.store_transactions
# MAGIC ALTER TABLE rcg_employee_assistant.bronze.store_transactions
# MAGIC ADD CONSTRAINT pk_store_transactions PRIMARY KEY (transaction_id);
# MAGIC
# MAGIC -- Drop existing primary key constraint if it exists
# MAGIC ALTER TABLE rcg_employee_assistant.silver.fct_transactions
# MAGIC DROP CONSTRAINT IF EXISTS pk_fct_transactions;
# MAGIC
# MAGIC -- Define primary and foreign keys for rcg_employee_assistant.silver.fct_transactions
# MAGIC ALTER TABLE rcg_employee_assistant.silver.fct_transactions
# MAGIC ADD CONSTRAINT pk_fct_transactions PRIMARY KEY (transaction_id);
# MAGIC
# MAGIC -- Ensure store_id is not nullable in rcg_employee_assistant.bronze.store_transactions
# MAGIC ALTER TABLE rcg_employee_assistant.bronze.store_transactions
# MAGIC ALTER COLUMN store_id SET NOT NULL;
# MAGIC
# MAGIC -- Ensure store_id is not nullable in rcg_employee_assistant.silver.fct_transactions
# MAGIC ALTER TABLE rcg_employee_assistant.silver.fct_transactions
# MAGIC ALTER COLUMN store_id SET NOT NULL;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Drop existing primary key constraint if it exists
# MAGIC ALTER TABLE rcg_employee_assistant.silver.fct_transactions_line_items
# MAGIC DROP CONSTRAINT IF EXISTS pk_fct_transactions_line_items;
# MAGIC
# MAGIC -- Change the nullability of transaction_id and product_id columns
# MAGIC ALTER TABLE rcg_employee_assistant.silver.fct_transactions_line_items
# MAGIC ALTER COLUMN transaction_id SET NOT NULL;
# MAGIC
# MAGIC ALTER TABLE rcg_employee_assistant.silver.fct_transactions_line_items
# MAGIC ALTER COLUMN product_id SET NOT NULL;
# MAGIC
# MAGIC -- Define primary and foreign keys for rcg_employee_assistant.silver.fct_transactions_line_items
# MAGIC ALTER TABLE rcg_employee_assistant.silver.fct_transactions_line_items
# MAGIC ADD CONSTRAINT pk_fct_transactions_line_items PRIMARY KEY (transaction_id, product_id);

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Drop existing primary key constraint if it exists
# MAGIC ALTER TABLE rcg_employee_assistant.gold.hourly_transactions_mv
# MAGIC DROP CONSTRAINT IF EXISTS pk_hourly_transactions_mv;
# MAGIC
# MAGIC -- Define primary and foreign keys for rcg_employee_assistant.gold.hourly_transactions_mv
# MAGIC ALTER TABLE rcg_employee_assistant.gold.hourly_transactions_mv
# MAGIC ADD CONSTRAINT pk_hourly_transactions_mv PRIMARY KEY (store_id, refresh_time);

# COMMAND ----------

# Define the schema for the dim_products table
PRODUCT_SCHEMA = StructType([
    StructField("product_id", StringType(), False),
    StructField("product_name", StringType(), False),
    StructField("category", StringType(), True),
    StructField("subcategory", StringType(), True),
    StructField("brand", StringType(), True),
    StructField("price", DoubleType(), True),
    StructField("unit_of_measure", StringType(), True),
    StructField("package_size", StringType(), True),
    StructField("supplier_id", StringType(), True),
    StructField("supplier_name", StringType(), True),
    StructField("is_perishable", BooleanType(), True),
    StructField("shelf_life_days", IntegerType(), True),
    StructField("description", StringType(), True)
])

PRODUCTS = {
    "Beer, Wine & Spirits": {
        "subcategories": ["Beer", "Wine", "Spirits", "Hard Seltzers", "Mixers", "Craft Beer", "Imported Beer", "Domestic Beer"],
        "products": {
            "Budweiser": [
                {"name": "Budweiser Original Lager", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer"},
                {"name": "Bud Light", "unit": "can", "perishable": False, "subcategory": "Domestic Beer"},
                {"name": "Budweiser Zero", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer"},
                {"name": "Bud Light Seltzer", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers"},
                {"name": "Budweiser Select", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer"},
                {"name": "Bud Light Lime", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer"},
                {"name": "Budweiser Copper Lager", "unit": "bottle", "perishable": False, "subcategory": "Domestic Beer"},
                {"name": "Bud Light Platinum", "unit": "can", "perishable": False, "subcategory": "Domestic Beer"}
            ],
            "Jack Daniel's": [
                {"name": "Jack Daniel's Old No. 7", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Jack Daniel's Tennessee Honey", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Jack Daniel's Tennessee Fire", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Jack Daniel's Single Barrel", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Jack Daniel's Gentleman Jack", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Jack Daniel's Tennessee Apple", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Jack Daniel's Tennessee Rye", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Jack Daniel's Winter Jack", "unit": "bottle", "perishable": False, "subcategory": "Spirits"}
            ],
            "Tito's": [
                {"name": "Tito's Handmade Vodka 750ml", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Tito's Handmade Vodka 1L", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Tito's Handmade Vodka 1.75L", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Tito's Handmade Vodka 375ml", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Tito's Handmade Vodka 200ml", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Tito's Handmade Vodka 50ml", "unit": "bottle", "perishable": False, "subcategory": "Spirits"},
                {"name": "Tito's Gift Set", "unit": "pack", "perishable": False, "subcategory": "Spirits"},
                {"name": "Tito's Party Pack", "unit": "pack", "perishable": False, "subcategory": "Spirits"}
            ],
            "White Claw": [
                {"name": "White Claw Black Cherry", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers"},
                {"name": "White Claw Mango", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers"},
                {"name": "White Claw Lime", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers"},
                {"name": "White Claw Raspberry", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers"},
                {"name": "White Claw Variety Pack", "unit": "pack", "perishable": False, "subcategory": "Hard Seltzers"},
                {"name": "White Claw Surge", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers"},
                {"name": "White Claw Pure", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers"},
                {"name": "White Claw Iced Tea", "unit": "can", "perishable": False, "subcategory": "Hard Seltzers"}
            ]
        }
    },
    "Baking Supplies": {
        "subcategories": ["Flour", "Sugar", "Baking Mixes", "Spices", "Extracts", "Decorations", "Nuts & Seeds", "Baking Chocolate"],
        "products": {
            "Pillsbury": [
                {"name": "Pillsbury All Purpose Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "Pillsbury Best Bread Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "Pillsbury Self-Rising Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "Pillsbury Cake Mix Classic White", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Pillsbury Brownie Mix", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Pillsbury Pie Crust Mix", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Pillsbury Gluten Free Flour Blend", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "Pillsbury Cookie Mix", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"}
            ],
            "Betty Crocker": [
                {"name": "Betty Crocker Super Moist Cake Mix", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Betty Crocker Brownie Mix Supreme", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Betty Crocker Cookie Mix Sugar", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Betty Crocker Muffin Mix Blueberry", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Betty Crocker Bisquick Original", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Betty Crocker Frosting Creamy Vanilla", "unit": "can", "perishable": False, "subcategory": "Decorations"},
                {"name": "Betty Crocker Pancake Mix Complete", "unit": "box", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Betty Crocker Decorating Icing", "unit": "tube", "perishable": False, "subcategory": "Decorations"}
            ],
            "King Arthur": [
                {"name": "King Arthur All-Purpose Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "King Arthur Bread Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "King Arthur Whole Wheat Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "King Arthur Gluten-Free Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "King Arthur Cake Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "King Arthur Pastry Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "King Arthur Pizza Flour Blend", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "King Arthur Self-Rising Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"}
            ],
            "Domino": [
                {"name": "Domino Pure Cane Granulated Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "Domino Light Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "Domino Dark Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "Domino Powdered Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "Domino Organic Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "Domino Demerara Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "Domino Sugar Cubes", "unit": "box", "perishable": False, "subcategory": "Sugar"},
                {"name": "Domino Sugar Free Sweetener", "unit": "pack", "perishable": False, "subcategory": "Sugar"}
            ],
            "McCormick": [
                {"name": "McCormick Pure Vanilla Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "McCormick Ground Cinnamon", "unit": "oz", "perishable": False, "subcategory": "Spices"},
                {"name": "McCormick Ground Nutmeg", "unit": "oz", "perishable": False, "subcategory": "Spices"},
                {"name": "McCormick Almond Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "McCormick Pumpkin Pie Spice", "unit": "oz", "perishable": False, "subcategory": "Spices"},
                {"name": "McCormick Food Coloring", "unit": "pack", "perishable": False, "subcategory": "Decorations"},
                {"name": "McCormick Pure Lemon Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "McCormick Ground Ginger", "unit": "oz", "perishable": False, "subcategory": "Spices"}
            ],
            "Ghirardelli": [
                {"name": "Ghirardelli Semi-Sweet Chocolate Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Ghirardelli Baking Cocoa Powder", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Ghirardelli White Chocolate Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Ghirardelli Dark Chocolate Melting Wafers", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Ghirardelli Milk Chocolate Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Ghirardelli Bittersweet Chocolate Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Ghirardelli Caramel Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Ghirardelli Ground Chocolate", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"}
            ],
            "Nestle Toll House": [
                {"name": "Nestle Toll House Semi-Sweet Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Nestle Toll House Dark Chocolate Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Nestle Toll House White Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Nestle Toll House Butterscotch Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Nestle Toll House Cocoa Powder", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Nestle Toll House Premier White Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Nestle Toll House Milk Chocolate Morsels", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Nestle Toll House Peanut Butter Chips", "unit": "oz", "perishable": False, "subcategory": "Baking Chocolate"}
            ],
            "Bob's Red Mill": [
                {"name": "Bob's Red Mill Organic All Purpose Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "Bob's Red Mill Almond Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "Bob's Red Mill Coconut Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "Bob's Red Mill Baking Soda", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Bob's Red Mill Baking Powder", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Bob's Red Mill Xanthan Gum", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Bob's Red Mill Vital Wheat Gluten", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Bob's Red Mill Cornstarch", "unit": "lb", "perishable": False, "subcategory": "Baking Mixes"}
            ],
            "Wilton": [
                {"name": "Wilton Vanilla Buttercream Frosting", "unit": "can", "perishable": False, "subcategory": "Decorations"},
                {"name": "Wilton Sprinkles Assortment", "unit": "pack", "perishable": False, "subcategory": "Decorations"},
                {"name": "Wilton Gel Food Coloring", "unit": "pack", "perishable": False, "subcategory": "Decorations"},
                {"name": "Wilton Candy Melts", "unit": "pack", "perishable": False, "subcategory": "Baking Chocolate"},
                {"name": "Wilton Meringue Powder", "unit": "oz", "perishable": False, "subcategory": "Baking Mixes"},
                {"name": "Wilton Decorating Tips Set", "unit": "pack", "perishable": False, "subcategory": "Decorations"},
                {"name": "Wilton Fondant", "unit": "pack", "perishable": False, "subcategory": "Decorations"},
                {"name": "Wilton Cake Decorating Kit", "unit": "pack", "perishable": False, "subcategory": "Decorations"}
            ],
            "C&H": [
                {"name": "C&H Pure Cane Granulated Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "C&H Pure Cane Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "C&H Powdered Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "C&H Organic Raw Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "C&H Golden Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "C&H Baker's Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "C&H Superfine Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"},
                {"name": "C&H Pure Cane Dark Brown Sugar", "unit": "lb", "perishable": False, "subcategory": "Sugar"}
            ],
            "Nielsen-Massey": [
                {"name": "Nielsen-Massey Madagascar Bourbon Pure Vanilla Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "Nielsen-Massey Pure Almond Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "Nielsen-Massey Pure Peppermint Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "Nielsen-Massey Pure Chocolate Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "Nielsen-Massey Pure Coffee Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "Nielsen-Massey Pure Orange Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "Nielsen-Massey Pure Lemon Extract", "unit": "oz", "perishable": False, "subcategory": "Extracts"},
                {"name": "Nielsen-Massey Vanilla Bean Paste", "unit": "oz", "perishable": False, "subcategory": "Extracts"}
            ],
            "Diamond": [
                {"name": "Diamond Chopped Walnuts", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds"},
                {"name": "Diamond Sliced Almonds", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds"},
                {"name": "Diamond Pecan Halves", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds"},
                {"name": "Diamond Ground Almond Flour", "unit": "lb", "perishable": False, "subcategory": "Flour"},
                {"name": "Diamond Chopped Pecans", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds"},
                {"name": "Diamond Slivered Almonds", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds"},
                {"name": "Diamond Pine Nuts", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds"},
                {"name": "Diamond Macadamia Nuts", "unit": "oz", "perishable": False, "subcategory": "Nuts & Seeds"}
            ]
        }
    },
    "Baby Products": {
        "subcategories": ["Diapers", "Baby Food", "Baby Wipes", "Baby Formula", "Baby Care", "Baby Gear", "Baby Bath", "Baby Health"],
        "products": {
            "Pampers": [
                {"name": "Pampers Swaddlers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Pampers Baby Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes"},
                {"name": "Pampers Cruisers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Pampers Baby Dry Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Pampers Pure Protection Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Pampers Aqua Pure Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes"},
                {"name": "Pampers Easy Ups Training Pants", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Pampers Overnight Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers"}
            ],
            "Huggies": [
                {"name": "Huggies Little Snugglers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Huggies Natural Care Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes"},
                {"name": "Huggies Little Movers Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Huggies Special Delivery Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Huggies Pull-Ups Training Pants", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Huggies Overnight Diapers", "unit": "pack", "perishable": False, "subcategory": "Diapers"},
                {"name": "Huggies One & Done Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes"},
                {"name": "Huggies Simply Clean Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes"}
            ],
            "Gerber": [
                {"name": "Gerber Organic Baby Food", "unit": "jar", "perishable": True, "subcategory": "Baby Food"},
                {"name": "Gerber Puffs Cereal Snack", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Gerber Graduates Meals", "unit": "pack", "perishable": True, "subcategory": "Baby Food"},
                {"name": "Gerber Baby Cereal", "unit": "box", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Gerber Fruit & Veggie Melts", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Gerber Lil' Mixers", "unit": "pack", "perishable": True, "subcategory": "Baby Food"},
                {"name": "Gerber Teething Biscuits", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Gerber Yogurt Melts", "unit": "pack", "perishable": False, "subcategory": "Baby Food"}
            ],
            "Similac": [
                {"name": "Similac Advance Infant Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Similac Sensitive Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Similac Pro-Advance Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Similac Pro-Sensitive Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Similac Alimentum Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Similac NeoSure Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Similac For Supplementation", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Similac Total Comfort Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"}
            ],
            "Enfamil": [
                {"name": "Enfamil NeuroPro Infant Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Enfamil Gentlease Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Enfamil A.R. Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Enfamil Enspire Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Enfamil Premium Infant Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Enfamil ProSobee Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Enfamil Reguline Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Enfamil Nutramigen Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"}
            ],
            "Johnson's Baby": [
                {"name": "Johnson's Baby Shampoo", "unit": "bottle", "perishable": False, "subcategory": "Baby Bath"},
                {"name": "Johnson's Baby Lotion", "unit": "bottle", "perishable": False, "subcategory": "Baby Care"},
                {"name": "Johnson's Baby Powder", "unit": "bottle", "perishable": False, "subcategory": "Baby Care"},
                {"name": "Johnson's Baby Oil", "unit": "bottle", "perishable": False, "subcategory": "Baby Care"},
                {"name": "Johnson's Baby Wash", "unit": "bottle", "perishable": False, "subcategory": "Baby Bath"},
                {"name": "Johnson's Baby Bubble Bath", "unit": "bottle", "perishable": False, "subcategory": "Baby Bath"},
                {"name": "Johnson's Baby Moisturizing Cream", "unit": "jar", "perishable": False, "subcategory": "Baby Care"},
                {"name": "Johnson's Baby Diaper Rash Cream", "unit": "tube", "perishable": False, "subcategory": "Baby Care"}
            ],
            "Earth's Best": [
                {"name": "Earth's Best Organic Baby Formula", "unit": "can", "perishable": False, "subcategory": "Baby Formula"},
                {"name": "Earth's Best Organic Baby Food", "unit": "jar", "perishable": True, "subcategory": "Baby Food"},
                {"name": "Earth's Best Organic Infant Cereal", "unit": "box", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Earth's Best Organic Snacks", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Earth's Best Organic Baby Wipes", "unit": "pack", "perishable": False, "subcategory": "Baby Wipes"},
                {"name": "Earth's Best Organic Teething Biscuits", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Earth's Best Organic Toddler Snacks", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Earth's Best Organic Baby Care", "unit": "bottle", "perishable": False, "subcategory": "Baby Care"}
            ],
            "Plum Organics": [
                {"name": "Plum Organics Baby Food Pouches", "unit": "pouch", "perishable": True, "subcategory": "Baby Food"},
                {"name": "Plum Organics Teething Crackers", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Plum Organics Tot Snacks", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Plum Organics Mighty Snack Bars", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Plum Organics Super Puffs", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Plum Organics Mighty Morning Bars", "unit": "pack", "perishable": False, "subcategory": "Baby Food"},
                {"name": "Plum Organics Mighty Veggie Blends", "unit": "pouch", "perishable": True, "subcategory": "Baby Food"},
                {"name": "Plum Organics Mighty Protein & Fiber", "unit": "pouch", "perishable": True, "subcategory": "Baby Food"}
            ]
        }
    },
    "Beverages": {
        "subcategories": ["Soda", "Juice", "Water", "Coffee", "Tea", "Energy Drinks", "Sports Drinks"],
        "products": {
            "Coca-Cola": [
                {"name": "Coca-Cola Classic", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Diet Coke", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Coca-Cola Zero Sugar", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Sprite", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Fanta Orange", "unit": "can", "perishable": False, "subcategory": "Soda"}
            ],
            "Pepsi": [
                {"name": "Pepsi", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Diet Pepsi", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Pepsi Max", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Mountain Dew", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Sierra Mist", "unit": "can", "perishable": False, "subcategory": "Soda"}
            ],
            "Nestle": [
                {"name": "Nestle Pure Life Water", "unit": "bottle", "perishable": False, "subcategory": "Water"},
                {"name": "Nestle Milo", "unit": "can", "perishable": False, "subcategory": "Coffee"},
                {"name": "Nestle Coffee-Mate Creamer", "unit": "bottle", "perishable": True, "subcategory": "Coffee"}
            ],
            "Tropicana": [
                {"name": "Tropicana Orange Juice", "unit": "bottle", "perishable": True, "subcategory": "Juice"},
                {"name": "Tropicana Apple Juice", "unit": "bottle", "perishable": True, "subcategory": "Juice"},
                {"name": "Tropicana Lemonade", "unit": "bottle", "perishable": True, "subcategory": "Juice"}
            ],
            "Lipton": [
                {"name": "Lipton Iced Tea Lemon", "unit": "bottle", "perishable": False, "subcategory": "Tea"},
                {"name": "Lipton Green Tea Citrus", "unit": "bottle", "perishable": False, "subcategory": "Tea"},
                {"name": "Lipton Brisk Iced Tea", "unit": "can", "perishable": False, "subcategory": "Tea"}
            ],
            "Red Bull": [
                {"name": "Red Bull Energy Drink", "unit": "can", "perishable": False, "subcategory": "Energy Drinks"},
                {"name": "Red Bull Sugarfree", "unit": "can", "perishable": False, "subcategory": "Energy Drinks"},
                {"name": "Red Bull Tropical Edition", "unit": "can", "perishable": False, "subcategory": "Energy Drinks"}
            ],
            "Gatorade": [
                {"name": "Gatorade Thirst Quencher Lemon-Lime", "unit": "bottle", "perishable": False, "subcategory": "Sports Drinks"},
                {"name": "Gatorade Zero Glacier Freeze", "unit": "bottle", "perishable": False, "subcategory": "Sports Drinks"},
                {"name": "Gatorade Protein Shake", "unit": "bottle", "perishable": True, "subcategory": "Sports Drinks"}
            ],
            "Starbucks": [
                {"name": "Starbucks Frappuccino", "unit": "bottle", "perishable": True, "subcategory": "Coffee"},
                {"name": "Starbucks Doubleshot Espresso", "unit": "can", "perishable": True, "subcategory": "Coffee"},
                {"name": "Starbucks Cold Brew", "unit": "bottle", "perishable": True, "subcategory": "Coffee"}
            ],
            "Arizona": [
                {"name": "Arizona Green Tea", "unit": "can", "perishable": False, "subcategory": "Tea"},
                {"name": "Arizona Arnold Palmer", "unit": "can", "perishable": False, "subcategory": "Tea"},
                {"name": "Arizona Mucho Mango", "unit": "can", "perishable": False, "subcategory": "Juice"}
            ],
            "Dr Pepper": [
                {"name": "Dr Pepper Original", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Dr Pepper Cherry", "unit": "can", "perishable": False, "subcategory": "Soda"},
                {"name": "Dr Pepper & Cream Soda", "unit": "can", "perishable": False, "subcategory": "Soda"}
            ],
            "Monster": [
                {"name": "Monster Energy Original", "unit": "can", "perishable": False, "subcategory": "Energy Drinks"},
                {"name": "Monster Ultra Paradise", "unit": "can", "perishable": False, "subcategory": "Energy Drinks"},
                {"name": "Monster Mango Loco", "unit": "can", "perishable": False, "subcategory": "Energy Drinks"}
            ],
            "Aquafina": [
                {"name": "Aquafina Purified Water", "unit": "bottle", "perishable": False, "subcategory": "Water"},
                {"name": "Aquafina FlavorSplash Grape", "unit": "bottle", "perishable": False, "subcategory": "Water"},
                {"name": "Aquafina Sparkling Black Cherry", "unit": "can", "perishable": False, "subcategory": "Water"}
            ],
            "Minute Maid": [
                {"name": "Minute Maid Lemonade", "unit": "bottle", "perishable": True, "subcategory": "Juice"},
                {"name": "Minute Maid Fruit Punch", "unit": "bottle", "perishable": True, "subcategory": "Juice"},
                {"name": "Minute Maid Apple Juice", "unit": "bottle", "perishable": True, "subcategory": "Juice"}
            ],
            "Snapple": [
                {"name": "Snapple Peach Tea", "unit": "bottle", "perishable": False, "subcategory": "Tea"},
                {"name": "Snapple Lemon Tea", "unit": "bottle", "perishable": False, "subcategory": "Tea"},
                {"name": "Snapple Kiwi Strawberry", "unit": "bottle", "perishable": False, "subcategory": "Juice"}
            ],
            "V8": [
                {"name": "V8 Original Vegetable Juice", "unit": "bottle", "perishable": True, "subcategory": "Juice"},
                {"name": "V8 Splash Tropical Blend", "unit": "bottle", "perishable": True, "subcategory": "Juice"},
                {"name": "V8 Energy Pomegranate Blueberry", "unit": "can", "perishable": False, "subcategory": "Energy Drinks"}
            ]
        }
    },
    "Bakery": {
        "subcategories": ["Bread", "Pastries", "Cakes", "Cookies", "Bagels"],
        "products": {
            "Wonder": [
                {"name": "Wonder Classic White Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "Wonder Whole Wheat Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "Wonder Classic Hamburger Buns", "unit": "pack", "perishable": True, "subcategory": "Bread"}
            ],
            "Sara Lee": [
                {"name": "Sara Lee Classic Cheesecake", "unit": "piece", "perishable": True, "subcategory": "Cakes"},
                {"name": "Sara Lee Pound Cake", "unit": "piece", "perishable": True, "subcategory": "Cakes"},
                {"name": "Sara Lee Butter Streusel Coffee Cake", "unit": "piece", "perishable": True, "subcategory": "Cakes"}
            ],
            "Pepperidge Farm": [
                {"name": "Pepperidge Farm Milano Cookies", "unit": "pack", "perishable": False, "subcategory": "Cookies"},
                {"name": "Pepperidge Farm Goldfish Crackers", "unit": "pack", "perishable": False, "subcategory": "Cookies"},
                {"name": "Pepperidge Farm Cinnamon Swirl Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread"}
            ],
            "Entenmann's": [
                {"name": "Entenmann's Rich Frosted Donuts", "unit": "pack", "perishable": True, "subcategory": "Pastries"},
                {"name": "Entenmann's Little Bites Muffins", "unit": "pack", "perishable": True, "subcategory": "Pastries"},
                {"name": "Entenmann's Crumb Cake", "unit": "pack", "perishable": True, "subcategory": "Cakes"}
            ],
            "Hostess": [
                {"name": "Hostess Twinkies", "unit": "pack", "perishable": True, "subcategory": "Pastries"},
                {"name": "Hostess CupCakes", "unit": "pack", "perishable": True, "subcategory": "Pastries"},
                {"name": "Hostess Donettes", "unit": "pack", "perishable": True, "subcategory": "Pastries"}
            ],
            "Thomas'": [
                {"name": "Thomas' English Muffins", "unit": "pack", "perishable": True, "subcategory": "Bread"},
                {"name": "Thomas' Bagels", "unit": "pack", "perishable": True, "subcategory": "Bagels"},
                {"name": "Thomas' Swirl Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread"}
            ],
            "King's Hawaiian": [
                {"name": "King's Hawaiian Sweet Rolls", "unit": "pack", "perishable": True, "subcategory": "Bread"},
                {"name": "King's Hawaiian Mini Sub Rolls", "unit": "pack", "perishable": True, "subcategory": "Bread"},
                {"name": "King's Hawaiian Round Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread"}
            ],
            "Arnold": [
                {"name": "Arnold Whole Grains Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "Arnold Sandwich Thins", "unit": "pack", "perishable": True, "subcategory": "Bread"},
                {"name": "Arnold Country White Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread"}
            ],
            "Nature's Own": [
                {"name": "Nature's Own Honey Wheat Bread", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "Nature's Own Butterbread", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "Nature's Own 100% Whole Wheat", "unit": "loaf", "perishable": True, "subcategory": "Bread"}
            ],
            "Dave's Killer Bread": [
                {"name": "Dave's Killer Bread 21 Whole Grains", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "Dave's Killer Bread Good Seed", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "Dave's Killer Bread Powerseed", "unit": "loaf", "perishable": True, "subcategory": "Bread"}
            ],
            "La Brea Bakery": [
                {"name": "La Brea Bakery French Baguette", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "La Brea Bakery Sourdough Loaf", "unit": "loaf", "perishable": True, "subcategory": "Bread"},
                {"name": "La Brea Bakery Ciabatta Rolls", "unit": "pack", "perishable": True, "subcategory": "Bread"}
            ]
        }
    },
    "Breakfast & Cereal": {
        "subcategories": ["Cereal", "Oatmeal", "Pancake Mix", "Granola"],
        "brands": {
            "Kellogg's": [
                {"name": "Kellogg's Corn Flakes", "unit": "box", "perishable": False, "subcategory": "Cereal"},
                {"name": "Kellogg's Frosted Flakes", "unit": "box", "perishable": False, "subcategory": "Cereal"}, 
                {"name": "Kellogg's Special K", "unit": "box", "perishable": False, "subcategory": "Cereal"}
            ],
            "General Mills": [
                {"name": "Cheerios", "unit": "box", "perishable": False, "subcategory": "Cereal"},
                {"name": "Lucky Charms", "unit": "box", "perishable": False, "subcategory": "Cereal"},
                {"name": "Cinnamon Toast Crunch", "unit": "box", "perishable": False, "subcategory": "Cereal"}
            ],
            "Quaker": [
                {"name": "Quaker Instant Oatmeal", "unit": "box", "perishable": False, "subcategory": "Oatmeal"},
                {"name": "Quaker Life Cereal", "unit": "box", "perishable": False, "subcategory": "Cereal"},
                {"name": "Quaker Granola Bars", "unit": "box", "perishable": False, "subcategory": "Granola"}
            ],
            "Nature Valley": [
                {"name": "Nature Valley Crunchy Granola Bars", "unit": "box", "perishable": False, "subcategory": "Granola"},
                {"name": "Nature Valley Sweet & Salty Nut Bars", "unit": "box", "perishable": False, "subcategory": "Granola"}
            ],
            "Aunt Jemima": [
                {"name": "Aunt Jemima Pancake Mix", "unit": "box", "perishable": False, "subcategory": "Pancake Mix"},
                {"name": "Aunt Jemima Syrup", "unit": "bottle", "perishable": False, "subcategory": "Pancake Mix"}
            ]
        }
    },
    "Dairy": {
        "subcategories": ["Milk", "Cheese", "Yogurt", "Butter", "Cream", "Sour Cream", "Cottage Cheese", "Ice Cream"],
        "products": {
            "Land O'Lakes": [
                {"name": "Land O'Lakes Butter with Canola Oil", "unit": "pack", "perishable": True, "subcategory": "Butter"},
                {"name": "Land O'Lakes European Style Butter", "unit": "pack", "perishable": True, "subcategory": "Butter"},
                {"name": "Land O'Lakes Half & Half Creamer", "unit": "carton", "perishable": True, "subcategory": "Cream"},
                {"name": "Land O'Lakes Heavy Whipping Cream", "unit": "carton", "perishable": True, "subcategory": "Cream"},
                {"name": "Land O'Lakes Light Butter Spread", "unit": "tub", "perishable": True, "subcategory": "Butter"},
                {"name": "Land O'Lakes Salted Butter Sticks", "unit": "pack", "perishable": True, "subcategory": "Butter"}
            ],
            "Kraft": [
                {"name": "Kraft Singles American Cheese Slices", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Kraft Sharp Cheddar Cheese Block", "unit": "block", "perishable": True, "subcategory": "Cheese"},
                {"name": "Kraft Shredded Mozzarella Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Kraft Mexican Style Cheese Blend", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Kraft Philadelphia Cream Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Kraft Parmesan Grated Cheese", "unit": "bottle", "perishable": True, "subcategory": "Cheese"}
            ],
            "Yoplait": [
                {"name": "Yoplait Original Strawberry Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Yoplait Light Vanilla Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Yoplait Greek Blueberry Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Yoplait Whips! Chocolate Mousse", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Yoplait Go-GURT Portable Yogurt", "unit": "pack", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Yoplait Oui French Style Yogurt", "unit": "jar", "perishable": True, "subcategory": "Yogurt"}
            ],
            "Chobani": [
                {"name": "Chobani Greek Yogurt Strawberry", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Chobani Zero Sugar Plain Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Chobani Flip Almond Coco Loco", "unit": "pack", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Chobani Complete Vanilla Shake", "unit": "bottle", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Chobani Probiotic Drink", "unit": "bottle", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Chobani Less Sugar Vanilla & Cinnamon", "unit": "cup", "perishable": True, "subcategory": "Yogurt"}
            ],
            "Horizon Organic": [
                {"name": "Horizon Organic Whole Milk", "unit": "carton", "perishable": True, "subcategory": "Milk"},
                {"name": "Horizon Organic 2% Milk", "unit": "carton", "perishable": True, "subcategory": "Milk"},
                {"name": "Horizon Organic Heavy Cream", "unit": "carton", "perishable": True, "subcategory": "Cream"},
                {"name": "Horizon Organic String Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Horizon Organic Butter", "unit": "pack", "perishable": True, "subcategory": "Butter"},
                {"name": "Horizon Organic Chocolate Milk", "unit": "carton", "perishable": True, "subcategory": "Milk"}
            ],
            "Tillamook": [
                {"name": "Tillamook Sharp Cheddar Cheese", "unit": "block", "perishable": True, "subcategory": "Cheese"},
                {"name": "Tillamook Ice Cream Vanilla Bean", "unit": "tub", "perishable": True, "subcategory": "Ice Cream"},
                {"name": "Tillamook Greek Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Tillamook Medium Cheddar Slices", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Tillamook Farmstyle Cream Cheese Spread", "unit": "tub", "perishable": True, "subcategory": "Cheese"},
                {"name": "Tillamook Premium Sour Cream", "unit": "tub", "perishable": True, "subcategory": "Sour Cream"}
            ],
            "Daisy": [
                {"name": "Daisy Pure & Natural Sour Cream", "unit": "tub", "perishable": True, "subcategory": "Sour Cream"},
                {"name": "Daisy Light Sour Cream", "unit": "tub", "perishable": True, "subcategory": "Sour Cream"},
                {"name": "Daisy Cottage Cheese 4%", "unit": "tub", "perishable": True, "subcategory": "Cottage Cheese"},
                {"name": "Daisy Low Fat Cottage Cheese", "unit": "tub", "perishable": True, "subcategory": "Cottage Cheese"},
                {"name": "Daisy Squeeze Sour Cream", "unit": "bottle", "perishable": True, "subcategory": "Sour Cream"}
            ],
            "Breyers": [
                {"name": "Breyers Natural Vanilla Ice Cream", "unit": "tub", "perishable": True, "subcategory": "Ice Cream"},
                {"name": "Breyers Chocolate Ice Cream", "unit": "tub", "perishable": True, "subcategory": "Ice Cream"},
                {"name": "Breyers CarbSmart Vanilla", "unit": "tub", "perishable": True, "subcategory": "Ice Cream"},
                {"name": "Breyers Mint Chocolate Chip", "unit": "tub", "perishable": True, "subcategory": "Ice Cream"},
                {"name": "Breyers Non-Dairy Oreo", "unit": "tub", "perishable": True, "subcategory": "Ice Cream"}
            ],
            "Organic Valley": [
                {"name": "Organic Valley Whole Milk", "unit": "carton", "perishable": True, "subcategory": "Milk"},
                {"name": "Organic Valley Grass-fed Butter", "unit": "pack", "perishable": True, "subcategory": "Butter"},
                {"name": "Organic Valley String Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Organic Valley Heavy Whipping Cream", "unit": "carton", "perishable": True, "subcategory": "Cream"},
                {"name": "Organic Valley Raw Cheddar Cheese", "unit": "block", "perishable": True, "subcategory": "Cheese"}
            ],
            "Sargento": [
                {"name": "Sargento Sharp Cheddar Cheese Sticks", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Sargento Mozzarella String Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Sargento Balanced Breaks Snacks", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Sargento Shredded 4 Cheese Mexican", "unit": "pack", "perishable": True, "subcategory": "Cheese"},
                {"name": "Sargento Ultra Thin Swiss Cheese", "unit": "pack", "perishable": True, "subcategory": "Cheese"}
            ],
            "Dannon": [
                {"name": "Dannon Light & Fit Greek Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Dannon Activia Probiotic Yogurt", "unit": "pack", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Dannon Oikos Triple Zero", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Dannon Two Good Greek Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Dannon Light & Fit Cottage Cheese", "unit": "tub", "perishable": True, "subcategory": "Cottage Cheese"}
            ],
            "Cabot": [
                {"name": "Cabot Seriously Sharp Cheddar", "unit": "block", "perishable": True, "subcategory": "Cheese"},
                {"name": "Cabot Vermont Sharp Cheddar", "unit": "block", "perishable": True, "subcategory": "Cheese"},
                {"name": "Cabot Greek Yogurt", "unit": "cup", "perishable": True, "subcategory": "Yogurt"},
                {"name": "Cabot Cottage Cheese", "unit": "tub", "perishable": True, "subcategory": "Cottage Cheese"},
                {"name": "Cabot Light Sour Cream", "unit": "tub", "perishable": True, "subcategory": "Sour Cream"}
            ]
        }
    },
    "Meat": {
        "subcategories": ["Beef", "Chicken", "Pork", "Turkey", "Lamb", "Sausage", "Deli Meats", "Game Meat"],
        "products": {
            "Tyson": [
                {"name": "Tyson Fresh Chicken Wings", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Tyson Boneless Skinless Chicken Breasts", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Tyson Chicken Nuggets", "unit": "bag", "perishable": True, "subcategory": "Chicken"},
                {"name": "Tyson Grilled Chicken Strips", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Tyson Any'tizers Buffalo Wings", "unit": "box", "perishable": True, "subcategory": "Chicken"},
                {"name": "Tyson Air Fried Chicken Tenders", "unit": "box", "perishable": True, "subcategory": "Chicken"},
                {"name": "Tyson Chicken Thighs", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Tyson Ground Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken"}
            ],
            "Smithfield": [
                {"name": "Smithfield Thick Cut Bacon", "unit": "pack", "perishable": True, "subcategory": "Pork"},
                {"name": "Smithfield Center Cut Pork Chops", "unit": "pack", "perishable": True, "subcategory": "Pork"},
                {"name": "Smithfield Marinated Pork Tenderloin", "unit": "pack", "perishable": True, "subcategory": "Pork"},
                {"name": "Smithfield Spiral Ham", "unit": "pack", "perishable": True, "subcategory": "Pork"},
                {"name": "Smithfield Baby Back Ribs", "unit": "pack", "perishable": True, "subcategory": "Pork"},
                {"name": "Smithfield Breakfast Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Smithfield Ham Steaks", "unit": "pack", "perishable": True, "subcategory": "Pork"},
                {"name": "Smithfield Italian Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"}
            ],
            "Perdue": [
                {"name": "Perdue Fresh Whole Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Perdue Boneless Skinless Chicken Breasts", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Perdue Ground Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Perdue Short Cuts Grilled Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Perdue Perfect Portions Chicken", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Perdue Chicken Drumsticks", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Perdue Chicken Wings", "unit": "pack", "perishable": True, "subcategory": "Chicken"},
                {"name": "Perdue Organic Chicken Thighs", "unit": "pack", "perishable": True, "subcategory": "Chicken"}
            ],
            "Hormel": [
                {"name": "Hormel Black Label Bacon", "unit": "pack", "perishable": True, "subcategory": "Pork"},
                {"name": "Hormel Natural Choice Deli Turkey", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Hormel Pepperoni", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Hormel Cure 81 Ham", "unit": "pack", "perishable": True, "subcategory": "Pork"},
                {"name": "Hormel Natural Choice Roast Beef", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Hormel Canadian Bacon", "unit": "pack", "perishable": True, "subcategory": "Pork"},
                {"name": "Hormel Party Tray Assortment", "unit": "tray", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Hormel Spiced Ham", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"}
            ],
            "Oscar Mayer": [
                {"name": "Oscar Mayer Beef Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Oscar Mayer Turkey Bacon", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Oscar Mayer Bologna", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Oscar Mayer Deli Fresh Turkey Breast", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Oscar Mayer Hard Salami", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Oscar Mayer Beef Bologna", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Oscar Mayer Uncured Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Oscar Mayer Honey Ham", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"}
            ],
            "Jennie-O": [
                {"name": "Jennie-O Lean Ground Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Jennie-O Turkey Burgers", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Jennie-O Turkey Bacon", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Jennie-O Turkey Breast Roast", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Jennie-O Turkey Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Jennie-O Turkey Franks", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Jennie-O Turkey Breast Cutlets", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Jennie-O Taco Seasoned Ground Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey"}
            ],
            "Boar's Head": [
                {"name": "Boar's Head Ovengold Turkey Breast", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Boar's Head Black Forest Ham", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Boar's Head Genoa Salami", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Boar's Head Roast Beef", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Boar's Head Pepperoni", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Boar's Head Maple Glazed Turkey", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Boar's Head Pastrami", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Boar's Head Buffalo Style Chicken Breast", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"}
            ],
            "Hebrew National": [
                {"name": "Hebrew National Beef Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Hebrew National Quarter Pound Franks", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Hebrew National Beef Salami", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Hebrew National 97% Fat Free Beef Franks", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Hebrew National Beef Bologna", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Hebrew National Cocktail Franks", "unit": "pack", "perishable": True, "subcategory": "Beef"}
            ],
            "Hillshire Farm": [
                {"name": "Hillshire Farm Smoked Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Hillshire Farm Deli Select Ham", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Hillshire Farm Lit'l Smokies", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Hillshire Farm Turkey Breast", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"},
                {"name": "Hillshire Farm Polish Kielbasa", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Hillshire Farm Summer Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Hillshire Farm Bratwurst", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Hillshire Farm Roast Beef", "unit": "pack", "perishable": True, "subcategory": "Deli Meats"}
            ],
            "Jimmy Dean": [
                {"name": "Jimmy Dean Original Pork Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Jimmy Dean Breakfast Sausage Links", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Jimmy Dean Turkey Sausage Patties", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Jimmy Dean Hot Sausage Roll", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Jimmy Dean Bacon Breakfast Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Jimmy Dean Fully Cooked Sausage Links", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Jimmy Dean Country Mild Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Jimmy Dean Premium Pork Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"}
            ],
            "Butterball": [
                {"name": "Butterball Whole Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Butterball Turkey Breast", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Butterball Ground Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Butterball Turkey Bacon", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Butterball Turkey Burgers", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Butterball Turkey Sausage", "unit": "pack", "perishable": True, "subcategory": "Sausage"},
                {"name": "Butterball Smoked Turkey", "unit": "pack", "perishable": True, "subcategory": "Turkey"},
                {"name": "Butterball Turkey Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Turkey"}
            ],
            "Nathan's Famous": [
                {"name": "Nathan's Famous Beef Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Nathan's Famous Beef Franks", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Nathan's Famous Cocktail Franks", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Nathan's Famous Skinless Beef Franks", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Nathan's Famous Cheddar Cheese Hot Dogs", "unit": "pack", "perishable": True, "subcategory": "Beef"},
                {"name": "Nathan's Famous Quarter Pound Beef Franks", "unit": "pack", "perishable": True, "subcategory": "Beef"}
            ]
        }
    },
    "Produce": {
        "subcategories": ["Fruits", "Vegetables", "Herbs", "Salad Greens", "Mushrooms", "Organic Produce", "Fresh-Cut Produce", "Sprouts"],
        "products": {
            "Dole": [
                {"name": "Dole Bananas", "unit": "bunch", "perishable": True, "subcategory": "Fruits"},
                {"name": "Dole Pineapple Chunks", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Dole Mixed Greens Salad", "unit": "bag", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Dole Classic Coleslaw", "unit": "bag", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Dole Spring Mix", "unit": "container", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Dole Caesar Salad Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Dole Chopped Asian Salad Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Dole Fresh-Cut Apple Slices", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"}
            ],
            "Fresh Express": [
                {"name": "Fresh Express Baby Spinach", "unit": "bag", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Fresh Express Italian Salad Blend", "unit": "bag", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Fresh Express Caesar Supreme Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Fresh Express Sweet Hearts", "unit": "container", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Fresh Express Veggie Lovers", "unit": "bag", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Fresh Express Mediterranean Salad", "unit": "kit", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Fresh Express Butter Supreme", "unit": "bag", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Fresh Express Green & Crisp", "unit": "bag", "perishable": True, "subcategory": "Salad Greens"}
            ],
            "Earthbound Farm Organic": [
                {"name": "Earthbound Farm Organic Baby Spinach", "unit": "container", "perishable": True, "subcategory": "Organic Produce"},
                {"name": "Earthbound Farm Organic Spring Mix", "unit": "container", "perishable": True, "subcategory": "Organic Produce"},
                {"name": "Earthbound Farm Organic Baby Arugula", "unit": "container", "perishable": True, "subcategory": "Organic Produce"},
                {"name": "Earthbound Farm Organic Power Greens", "unit": "container", "perishable": True, "subcategory": "Organic Produce"},
                {"name": "Earthbound Farm Organic Baby Lettuce", "unit": "container", "perishable": True, "subcategory": "Organic Produce"},
                {"name": "Earthbound Farm Organic Kale", "unit": "bunch", "perishable": True, "subcategory": "Organic Produce"},
                {"name": "Earthbound Farm Organic Asian Salad Kit", "unit": "kit", "perishable": True, "subcategory": "Organic Produce"},
                {"name": "Earthbound Farm Organic Mixed Baby Herbs", "unit": "container", "perishable": True, "subcategory": "Herbs"}
            ],
            "Taylor Farms": [
                {"name": "Taylor Farms Mediterranean Crunch Chopped Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Taylor Farms Sweet Kale Chopped Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Taylor Farms Asian Chopped Salad", "unit": "kit", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Taylor Farms Buffalo Ranch Chopped Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Taylor Farms Avocado Ranch Chopped Kit", "unit": "kit", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Taylor Farms Diced Vegetables", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Taylor Farms Stir Fry Kit", "unit": "kit", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Taylor Farms Garden Vegetable Tray", "unit": "tray", "perishable": True, "subcategory": "Fresh-Cut Produce"}
            ],
            "Ocean Mist": [
                {"name": "Ocean Mist Fresh Artichokes", "unit": "pack", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Ocean Mist Brussels Sprouts", "unit": "bag", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Ocean Mist Fennel", "unit": "bulb", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Ocean Mist Romaine Hearts", "unit": "pack", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Ocean Mist Fresh Asparagus", "unit": "bunch", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Ocean Mist Broccoli Crowns", "unit": "pack", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Ocean Mist Cauliflower", "unit": "head", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Ocean Mist Season & Steam Vegetables", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"}
            ],
            "Mann's": [
                {"name": "Mann's Broccoli & Carrots", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Mann's Sugar Snap Peas", "unit": "pack", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Mann's Vegetable Medley", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Mann's Power Blend", "unit": "pack", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Mann's Rainbow Salad", "unit": "pack", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Mann's Sunny Shores", "unit": "pack", "perishable": True, "subcategory": "Salad Greens"},
                {"name": "Mann's Butternut Squash", "unit": "pack", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Mann's Veggie Rice Cauliflower", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"}
            ],
            "Green Giant Fresh": [
                {"name": "Green Giant Fresh Baby Carrots", "unit": "bag", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Green Giant Fresh Potato & Onion Medley", "unit": "pack", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Green Giant Fresh Cauliflower Crumbles", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Green Giant Fresh Zucchini Spirals", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Green Giant Fresh Sweet Corn", "unit": "pack", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Green Giant Fresh Brussels Sprouts", "unit": "bag", "perishable": True, "subcategory": "Vegetables"},
                {"name": "Green Giant Fresh Vegetable Bowl", "unit": "bowl", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Green Giant Fresh Herb Roasting Mix", "unit": "pack", "perishable": True, "subcategory": "Fresh-Cut Produce"}
            ],
            "Driscoll's": [
                {"name": "Driscoll's Strawberries", "unit": "pack", "perishable": True, "subcategory": "Fruits"},
                {"name": "Driscoll's Raspberries", "unit": "pack", "perishable": True, "subcategory": "Fruits"},
                {"name": "Driscoll's Blackberries", "unit": "pack", "perishable": True, "subcategory": "Fruits"},
                {"name": "Driscoll's Blueberries", "unit": "pack", "perishable": True, "subcategory": "Fruits"},
                {"name": "Driscoll's Organic Strawberries", "unit": "pack", "perishable": True, "subcategory": "Organic Produce"},
                {"name": "Driscoll's Mixed Berries Pack", "unit": "pack", "perishable": True, "subcategory": "Fruits"},
                {"name": "Driscoll's Limited Edition Berries", "unit": "pack", "perishable": True, "subcategory": "Fruits"},
                {"name": "Driscoll's Sweet Peak Berries", "unit": "pack", "perishable": True, "subcategory": "Fruits"}
            ],
            "Del Monte Fresh": [
                {"name": "Del Monte Gold Pineapple", "unit": "piece", "perishable": True, "subcategory": "Fruits"},
                {"name": "Del Monte Fresh Bananas", "unit": "bunch", "perishable": True, "subcategory": "Fruits"},
                {"name": "Del Monte Fresh Cut Fruit Bowl", "unit": "bowl", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Del Monte Melon Medley", "unit": "pack", "perishable": True, "subcategory": "Fruits"},
                {"name": "Del Monte Fresh Avocados", "unit": "pack", "perishable": True, "subcategory": "Fruits"},
                {"name": "Del Monte Tropical Fruit Bowl", "unit": "bowl", "perishable": True, "subcategory": "Fresh-Cut Produce"},
                {"name": "Del Monte Fresh Citrus Pack", "unit": "pack", "perishable": True, "subcategory": "Fruits"},
                {"name": "Del Monte Fresh Cut Mango", "unit": "cup", "perishable": True, "subcategory": "Fresh-Cut Produce"}
            ]
        }
    },
    "Frozen": {
        "subcategories": ["Ice Cream", "Frozen Meals", "Frozen Vegetables", "Frozen Desserts"],
        "products": {
            "Ben & Jerry's": [
                {"name": "Ben & Jerry's Chocolate Fudge Brownie Ice Cream", "subcategory": "Ice Cream"},
                {"name": "Ben & Jerry's Cherry Garcia Ice Cream", "subcategory": "Ice Cream"}
            ],
            "Stouffer's": [
                {"name": "Stouffer's Lasagna with Meat & Sauce", "subcategory": "Frozen Meals"},
                {"name": "Stouffer's Macaroni & Cheese", "subcategory": "Frozen Meals"}
            ],
            "Birds Eye": [
                {"name": "Birds Eye Steamfresh Broccoli Florets", "subcategory": "Frozen Vegetables"},
                {"name": "Birds Eye Voila! Garlic Chicken Meal", "subcategory": "Frozen Meals"}
            ],
            "Marie Callender's": [
                {"name": "Marie Callender's Dutch Apple Pie", "subcategory": "Frozen Desserts"},
                {"name": "Marie Callender's Chicken Pot Pie", "subcategory": "Frozen Meals"}
            ],
            "Haagen-Dazs": [
                {"name": "Haagen-Dazs Vanilla Ice Cream", "subcategory": "Ice Cream"},
                {"name": "Haagen-Dazs Chocolate Ice Cream", "subcategory": "Ice Cream"}
            ],
            "Lean Cuisine": [
                {"name": "Lean Cuisine Chicken Alfredo", "subcategory": "Frozen Meals"},
                {"name": "Lean Cuisine Spaghetti with Meat Sauce", "subcategory": "Frozen Meals"}
            ]
        }
    },
    "Snacks": {
        "subcategories": ["Chips", "Cookies", "Candy", "Nuts", "Popcorn"],
        "products": {
            "Lay's": [
                {"name": "Lay's Classic Potato Chips", "subcategory": "Chips"},
                {"name": "Lay's Sour Cream & Onion Chips", "subcategory": "Chips"}
            ],
            "Oreo": [
                {"name": "Oreo Original Cookies", "subcategory": "Cookies"},
                {"name": "Oreo Double Stuf Cookies", "subcategory": "Cookies"}
            ],
            "Hershey's": [
                {"name": "Hershey's Milk Chocolate Bar", "subcategory": "Candy"},
                {"name": "Hershey's Kisses", "subcategory": "Candy"}
            ],
            "Planters": [
                {"name": "Planters Salted Peanuts", "subcategory": "Nuts"},
                {"name": "Planters Honey Roasted Cashews", "subcategory": "Nuts"}
            ],
            "Orville Redenbacher's": [
                {"name": "Orville Redenbacher's Movie Theater Butter Popcorn", "subcategory": "Popcorn"},
                {"name": "Orville Redenbacher's SmartPop! Popcorn", "subcategory": "Popcorn"}
            ],
            "Pringles": [
                {"name": "Pringles Original", "subcategory": "Chips"},
                {"name": "Pringles Sour Cream & Onion", "subcategory": "Chips"},
                {"name": "Pringles BBQ", "subcategory": "Chips"}
            ]
        }
    },
    "Household": {
        "subcategories": ["Cleaning Supplies", "Paper Products", "Laundry Detergent", "Dish Soap"],
        "products": {
            "Clorox": [
                {"name": "Clorox Disinfecting Wipes", "subcategory": "Cleaning Supplies"},
                {"name": "Clorox Bleach", "subcategory": "Cleaning Supplies"},
                {"name": "Clorox ToiletWand", "subcategory": "Cleaning Supplies"},
                {"name": "Clorox Scentiva Multi-Surface Cleaner", "subcategory": "Cleaning Supplies"}
            ],
            "Bounty": [
                {"name": "Bounty Paper Towels", "subcategory": "Paper Products"},
                {"name": "Bounty Napkins", "subcategory": "Paper Products"},
                {"name": "Bounty Select-A-Size Paper Towels", "subcategory": "Paper Products"}
            ],
            "Tide": [
                {"name": "Tide PODS", "subcategory": "Laundry Detergent"},
                {"name": "Tide Liquid Laundry Detergent", "subcategory": "Laundry Detergent"},
                {"name": "Tide Powder Detergent", "subcategory": "Laundry Detergent"},
                {"name": "Tide Stain Remover", "subcategory": "Laundry Detergent"}
            ],
            "Dawn": [
                {"name": "Dawn Platinum Dish Soap", "subcategory": "Dish Soap"},
                {"name": "Dawn Powerwash Spray", "subcategory": "Dish Soap"},
                {"name": "Dawn Original Dishwashing Liquid", "subcategory": "Dish Soap"}
            ],
            "Lysol": [
                {"name": "Lysol Disinfectant Spray", "subcategory": "Cleaning Supplies"},
                {"name": "Lysol Toilet Bowl Cleaner", "subcategory": "Cleaning Supplies"},
                {"name": "Lysol All-Purpose Cleaner", "subcategory": "Cleaning Supplies"}
            ],
            "Swiffer": [
                {"name": "Swiffer WetJet", "subcategory": "Cleaning Supplies"},
                {"name": "Swiffer Dusters", "subcategory": "Cleaning Supplies"},
                {"name": "Swiffer Sweeper", "subcategory": "Cleaning Supplies"}
            ]
        }
    },
    "Health": {
        "subcategories": ["Vitamins", "Supplements", "First Aid", "Pain Relief"],
        "products": {
            "Nature Made": [
                {"name": "Nature Made Multivitamin Gummies", "subcategory": "Vitamins"},
                {"name": "Nature Made Vitamin C Tablets", "subcategory": "Vitamins"},
                {"name": "Nature Made Fish Oil Softgels", "subcategory": "Supplements"}
            ],
            "Centrum": [
                {"name": "Centrum Silver Multivitamin for Adults 50+", "subcategory": "Vitamins"},
                {"name": "Centrum Men Multivitamin", "subcategory": "Vitamins"},
                {"name": "Centrum Women Multivitamin", "subcategory": "Vitamins"}
            ],
            "Band-Aid": [
                {"name": "Band-Aid Adhesive Bandages (Star Wars Edition)", "subcategory": "First Aid"},
                {"name": "Band-Aid Hydro Seal Bandages", "subcategory": "First Aid"},
                {"name": "Band-Aid First Aid Kit", "subcategory": "First Aid"}
            ],
            "Tylenol": [
                {"name": "Tylenol Extra Strength Caplets", "subcategory": "Pain Relief"},
                {"name": "Tylenol PM Caplets", "subcategory": "Pain Relief"},
                {"name": "Tylenol Sinus Severe Daytime Caplets", "subcategory": "Pain Relief"}
            ],
            "Advil": [
                {"name": "Advil Liqui-Gels", "subcategory": "Pain Relief"},
                {"name": "Advil Tablets", "subcategory": "Pain Relief"},
                {"name": "Advil PM", "subcategory": "Pain Relief"}
            ],
            "Emergen-C": [
                {"name": "Emergen-C Vitamin C Drink Mix", "subcategory": "Supplements"},
                {"name": "Emergen-C Immune+ Gummies", "subcategory": "Supplements"}
            ]
        }
    },
    "Personal Care": {
        "subcategories": ["Shampoo", "Soap", "Toothpaste", "Deodorant", "Skincare"],
        "products": {
            "Pantene": [
                {"name": "Pantene Pro-V Daily Moisture Renewal Shampoo", "subcategory": "Shampoo"},
                {"name": "Pantene Miracle Rescue Deep Conditioner", "subcategory": "Shampoo"},
                {"name": "Pantene Gold Series Curl Defining Cream", "subcategory": "Shampoo"}
            ],
            "Dove": [
                {"name": "Dove Beauty Bar", "subcategory": "Soap"},
                {"name": "Dove Advanced Care Antiperspirant", "subcategory": "Deodorant"},
                {"name": "Dove Restoring Body Wash with Coconut Butter", "subcategory": "Soap"}
            ],
            "Colgate": [
                {"name": "Colgate Total Whitening Toothpaste", "subcategory": "Toothpaste"},
                {"name": "Colgate Optic White Toothpaste", "subcategory": "Toothpaste"},
                {"name": "Colgate 360° Toothbrush", "subcategory": "Toothpaste"}
            ],
            "Old Spice": [
                {"name": "Old Spice High Endurance Deodorant", "subcategory": "Deodorant"},
                {"name": "Old Spice Swagger Body Wash", "subcategory": "Soap"}
            ],
            "Neutrogena": [
                {"name": "Neutrogena Hydro Boost Water Gel", "subcategory": "Skincare"},
                {"name": "Neutrogena Oil-Free Acne Wash", "subcategory": "Skincare"},
                {"name": "Neutrogena Makeup Remover Cleansing Towelettes", "subcategory": "Skincare"}
            ],
            "Gillette": [
                {"name": "Gillette Fusion5 Razor", "subcategory": "Skincare"},
                {"name": "Gillette Shaving Cream", "subcategory": "Skincare"},
                {"name": "Gillette After Shave Gel", "subcategory": "Skincare"}
            ]
        }
    },
    "Canned Goods": {
        "subcategories": ["Canned Vegetables", "Canned Fruits", "Canned Soups", "Canned Meats"],
        "products": {
            "Campbell's": [
                {"name": "Campbell's Tomato Soup", "subcategory": "Canned Soups"},
                {"name": "Campbell's Chunky Chicken Noodle Soup", "subcategory": "Canned Soups"}
            ],
            "Del Monte": [
                {"name": "Del Monte Sliced Peaches", "subcategory": "Canned Fruits"},
                {"name": "Del Monte Green Beans", "subcategory": "Canned Vegetables"}
            ],
            "Hormel": [
                {"name": "Hormel Chili with Beans", "subcategory": "Canned Meats"},
                {"name": "Hormel Spam Classic", "subcategory": "Canned Meats"}
            ],
            "Progresso": [
                {"name": "Progresso Traditional Chicken Noodle Soup", "subcategory": "Canned Soups"},
                {"name": "Progresso Light Beef Pot Roast Soup", "subcategory": "Canned Soups"}
            ],
            "Green Giant": [
                {"name": "Green Giant Sweet Corn", "subcategory": "Canned Vegetables"},
                {"name": "Green Giant Green Beans", "subcategory": "Canned Vegetables"}
            ],
            "Libby's": [
                {"name": "Libby's Pumpkin", "subcategory": "Canned Vegetables"},
                {"name": "Libby's Corned Beef", "subcategory": "Canned Meats"}
            ]
        }
    },
    "Condiments": {
        "subcategories": ["Ketchup", "Mustard", "Mayonnaise", "Salad Dressings", "Spices"],
        "products": {
            "Heinz": [
                {"name": "Heinz Tomato Ketchup", "subcategory": "Ketchup"},
                {"name": "Heinz Yellow Mustard", "subcategory": "Mustard"}
            ],
            "French's": [
                {"name": "French's Classic Yellow Mustard", "subcategory": "Mustard"},
                {"name": "French's Crispy Fried Onions", "subcategory": "Spices"}
            ],
            "Hellmann's": [
                {"name": "Hellmann's Real Mayonnaise", "subcategory": "Mayonnaise"},
                {"name": "Hellmann's Light Mayonnaise", "subcategory": "Mayonnaise"}
            ],
            "Hidden Valley": [
                {"name": "Hidden Valley Original Ranch Dressing", "subcategory": "Salad Dressings"},
                {"name": "Hidden Valley Ranch Seasoning Mix", "subcategory": "Spices"}
            ],
            "McCormick": [
                {"name": "McCormick Ground Black Pepper", "subcategory": "Spices"},
                {"name": "McCormick Garlic Powder", "subcategory": "Spices"}
            ],
            "Tabasco": [
                {"name": "Tabasco Original Red Sauce", "subcategory": "Spices"},
                {"name": "Tabasco Green Jalapeño Sauce", "subcategory": "Spices"}
            ]
        }
    },
    "Pasta & Rice": {
        "subcategories": ["Pasta", "Rice", "Noodles", "Grains"],
        "products": {
            "Barilla": [
                {"name": "Barilla Spaghetti", "subcategory": "Pasta"},
                {"name": "Barilla Penne Pasta", "subcategory": "Pasta"}
            ],
            "Uncle Ben's": [
                {"name": "Uncle Ben's Ready Rice", "subcategory": "Rice"},
                {"name": "Uncle Ben's Long Grain & Wild Rice", "subcategory": "Rice"}
            ],
            "Ronzoni": [
                {"name": "Ronzoni Elbows", "subcategory": "Pasta"},
                {"name": "Ronzoni Lasagna Sheets", "subcategory": "Pasta"}
            ],
            "Quaker": [
                {"name": "Quaker Oats", "subcategory": "Grains"},
                {"name": "Quaker Instant Grits", "subcategory": "Grains"}
            ],
            "Minute Rice": [
                {"name": "Minute White Rice", "subcategory": "Rice"},
                {"name": "Minute Brown Rice", "subcategory": "Rice"}
            ]
        }
    },
    "Seafood": {
        "subcategories": ["Fish", "Shrimp", "Crab", "Lobster"],
        "products": {
            "Bumble Bee": [
                {"name": "Bumble Bee Chunk Light Tuna", "subcategory": "Fish"},
                {"name": "Bumble Bee Pink Salmon Pouch", "subcategory": "Fish"}
            ],
            "Chicken of the Sea": [
                {"name": "Chicken of the Sea Sardines", "subcategory": "Fish"},
                {"name": "Chicken of the Sea Chunk White Tuna in Water", "subcategory": "Fish"}
            ],
            "Gorton's": [
                {"name": "Gorton's Beer Battered Fish Fillets", "subcategory": "Fish"},
                {"name": "Gorton's Crunchy Breaded Fish Sticks", "subcategory": "Fish"}
            ],
            "SeaPak": [
                {"name": "SeaPak Shrimp Scampi", "subcategory": "Shrimp"},
                {"name": "SeaPak Jumbo Butterfly Shrimp", "subcategory": "Shrimp"}
            ]
        }
    },
    "Pet Supplies": {
        "subcategories": ["Dog Food", "Cat Food", "Pet Toys", "Pet Grooming"],
        "products": {
            "Purina": [
                {"name": "Purina Dog Chow", "subcategory": "Dog Food"},
                {"name": "Purina Cat Chow Complete Formula", "subcategory": "Cat Food"}
            ],
            "Pedigree": [
                {"name": "Pedigree Adult Dry Dog Food", "subcategory": "Dog Food"},
                {"name": "Pedigree Dentastix Treats", "subcategory": "Dog Food"}
            ],
            "Friskies": [
                {"name": "Friskies Seafood Sensations Dry Cat Food", "subcategory": "Cat Food"},
                {"name": "Friskies Lil' Soups Cat Food Topper", "subcategory": "Cat Food"}
            ],
            "Kong": [
                {"name": "Kong Classic Dog Toy", "subcategory": "Pet Toys"},
                {"name": "Kong Wubba Tug Toy", "subcategory": "Pet Toys"}
            ],
            "Blue Buffalo": [
                {"name": "Blue Buffalo Life Protection Formula", "subcategory": "Dog Food"},
                {"name": "Blue Buffalo Wilderness Cat Food", "subcategory": "Cat Food"}
            ]
        }
    }

}

# Suppliers
SUPPLIERS = [
    {"supplier_id": "sup_1", "supplier_name": "Supplier One"},
    {"supplier_id": "sup_2", "supplier_name": "Supplier Two"},
    {"supplier_id": "sup_3", "supplier_name": "Supplier Three"},
    {"supplier_id": "sup_4", "supplier_name": "Supplier Four"},
    {"supplier_id": "sup_5", "supplier_name": "Supplier Five"}
]


def generate_product_id(counter):
    return f"{counter}"

def generate_product_name(category, subcategory, brand):
    return f"{brand} {subcategory} {category}"

def generate_price():
    return round(random.uniform(1.0, 100.0), 2)

def generate_package_size(category):
    return f"{random.randint(1, 10)} {random.choice(UNITS_OF_MEASURE[category])}"

def generate_shelf_life(is_perishable):
    return random.randint(1, 30) if is_perishable else random.randint(180, 365)

def create_product_record(counter):
    category = random.choice(list(CATEGORIES.keys()))
    subcategory = random.choice(CATEGORIES[category]["subcategories"])
    brand = random.choice(CATEGORIES[category]["brands"])
    supplier = random.choice(SUPPLIERS)
    is_perishable = category in ["Dairy", "Meat", "Produce", "Bakery", "Seafood"]
    
    return {
        "product_id": generate_product_id(counter),
        "product_name": generate_product_name(category, subcategory, brand),
        "category": category,
        "subcategory": subcategory,
        "brand": brand,
        "price": generate_price(),
        "unit_of_measure": random.choice(UNITS_OF_MEASURE[category]),
        "package_size": generate_package_size(category),
        "supplier_id": supplier["supplier_id"],
        "supplier_name": supplier["supplier_name"],
        "is_perishable": is_perishable,
        "shelf_life_days": generate_shelf_life(is_perishable),
        "description": f"A {subcategory} from the {category} category."
    }

def generate_products(num_products=NUM_PRODUCTS):
    products = [create_product_record(i) for i in range(1, num_products + 1)]
    products_df = spark.createDataFrame(products, schema=PRODUCT_SCHEMA)
    products_df.write.format("delta").mode("overwrite").saveAsTable(f"{catalog_name}.{silver_schema}.dim_products")

generate_products