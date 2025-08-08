from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
import duckdb
from datetime import datetime, timezone
from routers import xbox_router




app = FastAPI(
    title="XBOX Games Data API",
    description="API for XBOX games data",
    version="1.0.0",
    docs_url=None,)



app.include_router(xbox_router.router, prefix="/api/v1", tags=["Xbox Games"])

@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(openapi_url=app.openapi_url, title=app.title + " - Swagger UI")


@app.on_event("startup")
def on_startup():
    app.duckdb_conn = duckdb.connect(database='C:/Users/Allen/OneDrive/Documents/sample_duckdb/lake.duckdb')
    app.duckdb_conn.execute("ATTACH 'ducklake:C:/Users/Allen/OneDrive/Documents/sample_duckdb/catalog.duckdb' AS my_lake (DATA_PATH 'C:/Users/Allen/OneDrive/Documents/sample_duckdb/data')")
    app.duckdb_conn.execute("USE my_lake")


@app.get("/health")
async def health_check():
    utc_now = datetime.now(timezone.utc).isoformat()
    return {"status": "healthy", "utc": utc_now}