# utils.py
import re
import json
import requests
from typing import List, Dict, Any
from groq import Groq
import google.generativeai as genai
from textblob import TextBlob
import nltk
from nltk.corpus import stopwords

# Download NLTK data (only first time)
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")
    nltk.download("stopwords")

class ProductAnalyzer:
    def __init__(self, api_keys: Dict[str, str] = {}):
        """
        api_keys: dictionary for any API keys like Groq, Google GenAI
        Example: {"GROQ_API_KEY": "...", "GENAI_API_KEY": "..."}
        """
        self.groq_api_key = api_keys.get("GROQ_API_KEY", "")
        self.genai_api_key = api_keys.get("GENAI_API_KEY", "")
        if self.genai_api_key:
            genai.configure(api_key=self.genai_api_key)

    # -------------------------
    # Example: Clean review text
    # -------------------------
    def clean_review(self, text: str) -> str:
        text = re.sub(r"\s+", " ", text)  # remove extra spaces
        text = re.sub(r"[^a-zA-Z0-9.,!? ]", "", text)  # remove special chars
        return text.strip()

    # -------------------------
    # Analyze sentiment using TextBlob
    # -------------------------
    def sentiment_score(self, text: str) -> Dict[str, Any]:
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        if polarity > 0.1:
            sentiment = "Positive"
        elif polarity < -0.1:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"
        return {"sentiment": sentiment, "polarity": polarity}

    # -------------------------
    # Example: summarize feature strengths
    # -------------------------
    def analyze_features(self, features: Dict[str, str]) -> Dict[str, str]:
        """
        features: {"Battery": "Excellent", "Camera": "Good", ...}
        returns same dict or processed dict
        """
        return features

    # -------------------------
    # Example: AI-powered insights (mock)
    # -------------------------
    def ai_insight(self, product_name: str, reviews: List[str]) -> str:
        if not self.genai_api_key:
            # fallback if no AI key
            return f"Summary for {product_name}: Mostly positive reviews."
        # Here you can call Google GenAI API
        prompt = f"Summarize reviews for {product_name}: {reviews}"
        response = genai.generate_text(model="models/text-bison-001", prompt=prompt)
        return response.text

    # -------------------------
    # Example: Combine all analysis
    # -------------------------
    def analyze_product(self, product_name: str, reviews: List[str], features: Dict[str, str]):
        cleaned_reviews = [self.clean_review(r) for r in reviews]
        sentiments = [self.sentiment_score(r) for r in cleaned_reviews]
        feature_analysis = self.analyze_features(features)
        insight = self.ai_insight(product_name, cleaned_reviews)
        return {
            "cleaned_reviews": cleaned_reviews,
            "sentiments": sentiments,
            "features": feature_analysis,
            "ai_insight": insight
        }
