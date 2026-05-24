import numpy as np
from scipy.spatial import KDTree
import ast

def build_kd_tree(df):
    """
    Takes your product dataframe, extracts the AI vectors, 
    and builds a highly efficient spatial KD-Tree in memory.
    """
    print("Building KD-Tree for fast spatial search...")
    # Convert the saved text vectors back into actual math arrays
    vectors = np.array([ast.literal_eval(v) for v in df['vector']])
    
    # Build the Tree (O(N log N) time complexity)
    tree = KDTree(vectors)
    return tree

def search_kd_tree(tree, df, query_vector, k=5):
    """
    Takes the user's search query (converted to a vector) and 
    finds the 'k' closest products in the KD-Tree.
    """
    # Query the tree for nearest neighbors (O(log N) time complexity)
    distances, indices = tree.query(query_vector, k=k)
    
    # Fetch and return those specific rows from your database
    return df.iloc[indices]
