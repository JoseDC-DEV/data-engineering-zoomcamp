import pandas as pd
from sqlalchemy import create_engine

# 1. Conexión a Postgres (desde tu Mac -> puerto expuesto 5433)
engine = create_engine('postgresql+psycopg://root:root@localhost:5433/ny_taxi')

# 2. Archivo y tabla destino
csv_file = 'yellow_tripdata_2021-01.csv.gz'
table_name = 'yellow_taxi_data'
chunksize = 100000

# 3. Leer por bloques y cargar
first_chunk = True

for df_chunk in pd.read_csv(
    csv_file,
    chunksize=chunksize,
    parse_dates=['tpep_pickup_datetime', 'tpep_dropoff_datetime']
):
    if first_chunk:
        df_chunk.to_sql(name=table_name, con=engine, if_exists='replace', index=False)
        first_chunk = False
        print("Tabla creada e insertado el primer bloque.")
    else:
        df_chunk.to_sql(name=table_name, con=engine, if_exists='append', index=False)
    print(f"Bloque insertado: {len(df_chunk)} filas")

print("Ingesta terminada.")