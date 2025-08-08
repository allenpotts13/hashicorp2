import duckdb

conn = duckdb.connect(database='C:/Users/Allen/OneDrive/Documents/sample_duckdb/lake.duckdb')

conn.execute("INSTALL 'ducklake'")
conn.execute("LOAD 'ducklake'")

conn.execute("ATTACH 'ducklake:C:/Users/Allen/OneDrive/Documents/sample_duckdb/catalog.duckdb' AS my_lake (DATA_PATH 'C:/Users/Allen/OneDrive/Documents/sample_duckdb/data')")
conn.execute("USE my_lake")

conn.execute("CREATE TABLE IF NOT EXISTS xbox AS SELECT * FROM 'c:/Users/Allen/Downloads/MyGameCollection_100725_135311.csv'")
result = conn.execute("SELECT * FROM xbox LIMIT 10").fetchall()
print(result)

conn.close()

