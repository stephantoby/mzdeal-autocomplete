from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from backend.search import load_products, search_products

app = FastAPI(title="Autocomplete API")
#ALLOWS FRONTEND TO ACCESS BACKEQND API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PRODUCTS = load_products()

@app.get("/api/autocomplete")
def autocomplete(query: str = Query(default="", description="Search query string"), limit: int = Query(default=5, ge=1, le=20, description="Maximum number of results to return"),
                 ) -> dict:
    results = search_products(query, PRODUCTS, limit)
    return {"query": query, "count": len(results), "results": results}