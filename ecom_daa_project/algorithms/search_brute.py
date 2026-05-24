import math

def dot_product(v1, v2):
    return sum(x * y for x, y in zip(v1, v2))

def magnitude(v):
    return math.sqrt(sum(x * x for x in v))

def cosine_similarity(v1, v2):
    if magnitude(v1) == 0 or magnitude(v2) == 0:
        return 0.0
    return dot_product(v1, v2) / (magnitude(v1) * magnitude(v2))

def brute_force_search(query_vector, database):
    best_match = None
    highest_sim = -1.0
    
    for product_id, vector in database:
        sim = cosine_similarity(query_vector, vector)
        if sim > highest_sim:
            highest_sim = sim
            best_match = product_id
            
    return best_match, highest_sim