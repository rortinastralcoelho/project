import pandas as pd
from sentence_transformers import SentenceTransformer
import numpy as np

def generate_mock_data():
    # We are adding product_name, price, and rating so the UI has data to display!
    products = [
        {"id": 1, "product_name": "Wireless Gaming Mouse", "category": "Electronics", "price": 49.99, "rating": 4.8},
        {"id": 2, "product_name": "Mechanical Keyboard Blue Switches", "category": "Electronics", "price": 89.99, "rating": 4.5},
        {"id": 3, "product_name": "Ergonomic Office Chair", "category": "Furniture", "price": 199.99, "rating": 4.7},
        {"id": 4, "product_name": "Noise Cancelling Headphones", "category": "Electronics", "price": 299.99, "rating": 4.9},
        {"id": 5, "product_name": "Standing Desk Converter", "category": "Furniture", "price": 149.99, "rating": 4.6}
    ]
    return pd.DataFrame(products)

def build_vector_database():
    print("Loading pre-trained MiniLM model...")
    model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
    
    df = generate_mock_data()
    
    print("Embedding product names...")
    # Updated to encode the correct 'product_name' column
    embeddings = model.encode(df['product_name'].tolist(), normalize_embeddings=True)
    
    df['vector'] = embeddings.tolist()
    df.to_csv("product_vectors.csv", index=False)
    print("Vector database successfully updated and saved to product_vectors.csv!")

if __name__ == "__main__":
    # This runs the database builder when you execute the file directly
    build_vector_database()

# --- LIVE FRONTEND SEARCH FUNCTION ---
search_model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

def get_embedding(text):
    """Converts frontend text into a vector for the KD-Tree"""
    embedding = search_model.encode(text, normalize_embeddings=True)
    return embedding.tolist()