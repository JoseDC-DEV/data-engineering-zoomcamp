import pandas as pd
from sqlalchemy import create_engine

# 1. Conexión a Postgres (tu Mac -> puerto 5433)
engine = create_engine('postgresql+psycopg://root:root@localhost:5433/ny_taxi')

# 2. Leer el CSV de zonas
df = pd.read_csv('taxi_zone_lookup.csv')

# 3. Cargar a la tabla 'zones' (reemplaza si ya existe)
df.to_sql(name='zones', con=engine, if_exists='replace', index=False)

print(f"Tabla 'zones' creada con {len(df)} filas.")
print("Columnas:", list(df.columns))