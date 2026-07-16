from fastapi import FastAPI, HTTPException, status
from database import supabase
# Create the FastAPI application.
app = FastAPI(title="Supabase Products API",
    description="Fetch product records from Supabase using FastAPI",
    version="1.0.0")

# Basic route used to confirm that FastAPI is running.

@app.get("/")
def home():
    return {
        "message": "FastAPI with Supabase is running"
    }
# Fetch all product rows from the Supabase products table.

@app.get("/products")
def get_products():
    try:
        response = (supabase.table("products").select("*").order("id").execute())
# Supabase stores selected rows inside response.data.
        return response.data
    except Exception as error:
# Print the technical error only in the backend terminal.
        print("Database error:", error)
# Return a controlled error message to the API client.
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE,detail="Unable to retrieve products from Supabase")