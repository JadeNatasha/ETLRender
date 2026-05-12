import os
from sqlmodel import create_engine

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://etl_render_user:Ks8z3Ji6id5YxVYqKtgXiszQlyr22Pct@dpg-d81ksp1o3t8c73d9u5e0-a.oregon-postgres.render.com/etl_render")

engine = create_engine(DATABASE_URL)