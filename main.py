from fastapi import FastAPI
from pydantic import BaseModel
from utils import ProductAnalyzer
from config import SERP_API_KEY, GROQ_API_KEY

app = FastAPI(title="Lovable Backend")

# Initialize analyzer
analyzer = ProductAnalyzer(groq_api_key=GROQ_API_KEY, serp_api_key=SERP_API_KEY)

class CompareRequest(BaseModel):
    product1: str
    product2: str
    budget: float = 50000

@app.post("/compare")
def compare_products(req: CompareRequest):
    # Use your existing functions to fetch reviews, calculate scores, etc.
    df1, err1 = analyzer.search_products(req.product1), None
    df2, err2 = analyzer.search_products(req.product2), None

    # Example simple response
    return {
        "product1_reviews": df1[:5] if df1 else [],
        "product2_reviews": df2[:5] if df2 else [],
        "message": "Use full analysis in the future"
    }
