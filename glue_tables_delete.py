import boto3

# Initialize Glue client
glue_client = boto3.client('glue', region_name='region_name')  # Replace 'your-region' with the correct region

# Specify the database name
database_name = "database_name"

# List all tables in the database with pagination
tables = []
next_token = None

while True:
    if next_token:
        response = glue_client.get_tables(DatabaseName=database_name, NextToken=next_token)
    else:
        response = glue_client.get_tables(DatabaseName=database_name)
    
    tables.extend([table['Name'] for table in response['TableList']])
    
    # Check if there's a next page
    next_token = response.get('NextToken')
    if not next_token:
        break

print(f"Total Tables in Database '{database_name}':", len(tables))
print("Tables:", tables)

# Drop all tables in the database
for table_name in tables:
    try:
        print(f"Dropping table: {table_name}")
        glue_client.delete_table(DatabaseName=database_name, Name=table_name)
        print(f"Successfully dropped table: {table_name}")
    except Exception as e:
        print(f"Error dropping table {table_name}: {str(e)}")

print(f"All tables in database '{database_name}' have been dropped.")
