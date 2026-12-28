import pandas as pd
from sqlalchemy import create_engine

# 1. Conexión desde tu Mac al contenedor de Postgres (puerto expuesto 5433)
engine = create_engine('postgresql+psycopg://root:root@localhost:5433/ny_taxi')

# 2. Archivo origen y tabla destino
parquet_file = 'green_tripdata_2025-11.parquet'
table_name = 'green_taxi_data'

# 3. Leer el archivo Parquet (usa pyarrow por debajo)
df = pd.read_parquet(parquet_file)

# 4. Cargar a Postgres
df.to_sql(name=table_name, con=engine, if_exists='replace', index=False)

print(f"Tabla '{table_name}' creada con {len(df)} filas.")
print("Columnas:", list(df.columns))