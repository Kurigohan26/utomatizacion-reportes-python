import pandas as pd
from sqlalchemy import create_engine
import os
from datetime import datetime

os.chdir(os.path.dirname(os.path.abspath(__file__)))
engine = create_engine('mysql+pymysql://root@127.0.0.1:3306/reportes')

def automatizar_carga_mejorada(archivo_csv):
    try:
        df = pd.read_csv(archivo_csv)
        
        # --- AGREGANDO COSAS NUEVAS ---
        # 1. Agregamos la fecha y hora actual automáticamente
        df['fecha_procesado'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # 2. Agregamos lógica: Si el estado es 'Fallido', la prioridad es 'Alta'
        df['prioridad'] = df['estado'].apply(lambda x: 'ALTA' if x == 'Fallido' else 'Baja')
        
        # Enviamos a una nueva tabla llamada 'monitoreo_detallado'
        df.to_sql('monitoreo_detallado', con=engine, if_exists='append', index=False)
        
        print("✅ ¡Sistema de monitoreo actualizado en MySQL!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

automatizar_carga_mejorada('datos_diarios.csv')