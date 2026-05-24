import sys
import pandas as pd
from sentence_transformers import SentenceTransformer
from algorithms.search_brute import brute_force_search
from algorithms.sort_merge import merge_sort
from algorithms.sort_heap import heap_sort
from algorithms.cart_hash import CartHashTable
from algorithms.billing_knapsack import optimize_budget

class EcomApp:
    def __init__(self):
        self.cart = CartHashTable(capacity=50)
        self.database = []
        self.raw_products = []
        self.model = None

    def initialize_system(self):
        print("\n[SYSTEM] Initializing E-Commerce Backend...")
        try:
            # Load the vector database we built in Step 1
            df = pd.read_csv("product_vectors.csv")
            import ast
            for _, row in df.iterrows():
                vector = ast.literal_eval(row['vector'])
                self.database.append((row['id'], vector))
                self.raw_products.append({"id": row['id'], "name": row['name'], "price": row['id'] * 120, "rating": row['id'] % 5 + 1})
            
            print("[SYSTEM] Loading ML Embedding Model (This takes a few seconds)...")
            self.model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
            print("[SYSTEM] System Ready!\n")
        except FileNotFoundError:
            print("[ERROR] product_vectors.csv not found. Did you run the embedder.py script?")
            sys.exit(1)

    def display_menu(self):
        print("="*40)
        print("   DAA E-COMMERCE ALGORITHM SHOWCASE   ")
        print("="*40)
        print("1. Semantic Product Search (Vector/Cosine)")
        print("2. View All Products (Sorted)")
        print("3. Cart Management (Hash Table)")
        print("4. Smart Budget Optimizer (Knapsack DP)")
        print("5. Exit")
        return input("Select an option (1-5): ")

    def run(self):
        self.initialize_system()
        
        while True:
            choice = self.display_menu()
            
            if choice == '1':
                query = input("\nEnter product to search (e.g., 'headphones'): ")
                query_vector = self.model.encode([query], normalize_embeddings=True)[0].tolist()
                best_match_id, sim_score = brute_force_search(query_vector, self.database)
                
                # Find product details
                product = next(p for p in self.raw_products if p['id'] == best_match_id)
                print(f"\n[SEARCH RESULT] Found: {product['name']} (Confidence: {sim_score:.2f})")
                print(f"Price: ${product['price']} | Rating: {product['rating']}/5")
                
            elif choice == '2':
                sort_algo = input("Sort by price using (1) Merge Sort or (2) Heap Sort? ")
                if sort_algo == '1':
                    sorted_prods = merge_sort(self.raw_products.copy(), 'price')
                    print("\n[MERGE SORT RESULTS]")
                else:
                    sorted_prods = heap_sort(self.raw_products.copy(), 'price')
                    print("\n[HEAP SORT RESULTS]")
                    
                for p in sorted_prods:
                    print(f"ID: {p['id']} | {p['name']} | Price: ${p['price']}")
                    
            elif choice == '3':
                action = input("\n(1) Add item, (2) Remove item, (3) View Cart: ")
                if action == '1':
                    pid = int(input("Enter Product ID to add: "))
                    prod = next((p for p in self.raw_products if p['id'] == pid), None)
                    if prod:
                        self.cart.add_item(pid, prod)
                        print(f"Added {prod['name']} to cart (O(1) Hash Insert).")
                    else:
                        print("Invalid ID.")
                elif action == '2':
                    pid = int(input("Enter Product ID to remove: "))
                    if self.cart.remove_item(pid):
                        print(f"Item removed (O(1) Hash Delete).")
                    else:
                        print("Item not in cart.")
                elif action == '3':
                    items = self.cart.view_cart()
                    print("\n--- YOUR CART ---")
                    for k, v in items:
                        print(f"- {v['name']} (Qty: {v.get('quantity', 1)})")
                        
            elif choice == '4':
                budget = float(input("\nEnter your maximum budget ($): "))
                print("\n[CALCULATING OPTIMAL COMBINATION USING 0/1 KNAPSACK...]")
                result = optimize_budget(self.raw_products, budget)
                
                print(f"\nMaximum Rating Achieved: {result['max_rating_achieved']}")
                print(f"Total Spent: ${result['total_spent']}")
                print("Items to Buy:")
                for item in result['selected_items']:
                    print(f"- {item['name']} (${item['price']})")
                    
            elif choice == '5':
                print("Exiting system. Goodbye!")
                break

if __name__ == "__main__":
    app = EcomApp()
    app.run()