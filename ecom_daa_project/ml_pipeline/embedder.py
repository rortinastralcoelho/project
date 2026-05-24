import pandas as pd
from sentence_transformers import SentenceTransformer
import numpy as np

def generate_mock_data():
    products = [
        {"id": 1, "name": "Wireless Gaming Mouse", "category": "Electronics"},
        {"id": 2, "name": "Mechanical Keyboard Blue Switches", "category": "Electronics"},
        {"id": 3, "name": "Ergonomic Office Chair", "category": "Furniture"},
        {"id": 4, "name": "Noise Cancelling Headphones", "category": "Electronics"},
        {"id": 5, "name": "Standing Desk Converter", "category": "Furniture"}
    ]
    return pd.DataFrame(products)

def build_vector_database():
    print("Loading pre-trained MiniLM model...")
    model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
    
    df = generate_mock_data()
    
    print("Embedding product names...")
    embeddings = model.encode(df['name'].tolist(), normalize_embeddings=True)
    
    df['vector'] = embeddings.tolist()
    df.to_csv("product_vectors.csv", index=False)
    print("Vector database saved to product_vectors.csv")

# THIS IS THE PART THAT WAS LIKELY MISSING!
if __name__ == "__main__":
    build_vector_database()