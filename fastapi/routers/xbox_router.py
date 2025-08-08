
from fastapi import APIRouter, HTTPException, Query
from fastapi import Request
from typing import List, Dict, Any

router = APIRouter()

# List all games
@router.get("/games", response_model=List[Dict[str, Any]])
async def list_games(request: Request):
	conn = request.app.duckdb_conn if hasattr(request.app, 'duckdb_conn') else None
	if conn is None:
		raise HTTPException(status_code=500, detail="Database connection not available.")
	cursor = conn.execute('SELECT * FROM xbox')
	columns = [desc[0] for desc in cursor.description]
	results = [dict(zip(columns, row)) for row in cursor.fetchall()]
	return results

# Search games by name
@router.get("/games/search", response_model=List[Dict[str, Any]])
async def search_games(request: Request, name: str = Query(..., description="Game name to search for")):
	conn = request.app.duckdb_conn if hasattr(request.app, 'duckdb_conn') else None
	if conn is None:
		raise HTTPException(status_code=500, detail="Database connection not available.")
	try:
		cursor = conn.execute("SELECT * FROM xbox WHERE LOWER(\"Game name\") LIKE LOWER(?)", (f"%{name}%",))
		columns = [desc[0] for desc in cursor.description]
		results = [dict(zip(columns, row)) for row in cursor.fetchall()]
		return results
	except Exception as e:
		raise HTTPException(status_code=500, detail=f"DuckDB error: {str(e)}")