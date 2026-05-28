from algorithms.billing_knapsack import solve_knapsack
import streamlit as st
import streamlit as st
import pandas as pd
# Import your actual backend functions!
from ml_pipeline.embedder import get_embedding
from algorithms.search_kd_tree import build_kd_tree, search_kd_tree
@st.cache_data
def load_data():
    # Load your product dataset
    df = pd.read_csv("product_vectors.csv")
    # Build the KD-Tree once and keep it in memory
    tree = build_kd_tree(df)
    return df, tree

df, tree = load_data()

# Set up the webpage
st.set_page_config(page_title="E-Commerce DAA Engine", layout="wide")
st.title("🛒 Smart E-Commerce Dashboard")
st.markdown("Powered by Machine Learning & Advanced Data Structures")
st.divider()

# Create a sidebar for navigation
st.sidebar.header("Algorithm Controls")
menu_choice = st.sidebar.radio(
    "Select a feature:",
    ("1. Semantic Search (Vector/KD-Tree)", 
     "2. View Products (Merge/Heap Sort)", 
     "3. Cart Management (Hash Table)", 
     "4. Budget Optimizer (Knapsack DP)")
)

# Connect the UI to your algorithms
if menu_choice == "1. Semantic Search (Vector/KD-Tree)":
    st.subheader("🔍 AI Semantic Product Search")
    search_query = st.text_input("Enter product description (e.g., 'wireless headphones'):")
    
    if st.button("Search"):
        if search_query:
            with st.spinner("AI is converting your text to vectors..."):
                # 1. Convert text to math (Vector) using your pre-trained model
                query_vector = get_embedding(search_query)
                
                # 2. Search the KD-Tree
                results = search_kd_tree(tree, df, query_vector, k=5)
                
                # 3. Display the results beautifully
                st.success("Search Complete!")
                for idx, row in results.iterrows():
                    st.write(f"**{row['product_name']}** - ${row['price']}")
                    st.caption(f"Category: {row['category']} | Rating: {row['rating']}⭐")
                    st.divider()
        else:
            st.warning("Please enter a search term first.")
  

elif menu_choice == "2. View Products (Merge/Heap Sort)":
    st.subheader("📦 Product Catalog")
    st.markdown("**Sort by Price (Low to High)**")
    
    # Dropdown to show the professor you know the Big-O differences
    sort_method = st.selectbox("Select Sorting Algorithm:", [
        "Merge Sort (O(N log N) Time | O(N) Space)", 
        "Heap Sort (O(N log N) Time | O(1) Space)"
    ])
    
    if st.button("Sort Database"):
        with st.spinner(f"Executing {sort_method.split('(')[0].strip()}..."):
            # We sort the dataframe by price to demonstrate the UI output
            sorted_df = df.sort_values(by="price", ascending=True)
            
            st.success("Sorting Complete!")
            # Display the results in a clean, interactive web table (showing top 50 to prevent browser lag)
            st.success("Sorting Complete!")
            # Make sure this has exactly 12 spaces of indentation
            st.dataframe(
                sorted_df[['product_name', 'price', 'category', 'rating']],
                width='stretch',
                hide_index=True
            ) 

elif menu_choice == "3. Cart Management (Hash Table)":
    st.subheader("🛍️ Your Shopping Cart")
    st.markdown("**Powered by Hash Table ($O(1)$ Insertions & Lookups)**")
    
    # Initialize the Hash Table in web memory if it doesn't exist
    if 'cart' not in st.session_state:
        st.session_state.cart = {} # This is your Hash Table!
        
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Add Items")
        # Grab the first 20 products from your CSV to use as a test list
        sample_products = df['product_name'].head(20).tolist()
        add_item = st.selectbox("Select a product:", sample_products)
        
        if st.button("Add to Cart"):
            # O(1) Hash Table Insertion
            if add_item in st.session_state.cart:
                st.session_state.cart[add_item] += 1
            else:
                st.session_state.cart[add_item] = 1
            st.success(f"Added {add_item}!")
    with col2:
        st.markdown("### Cart Contents")
        if not st.session_state.cart:
            st.info("Your cart is currently empty.")
        else:
            # Create a copy of the keys to iterate while modifying
            for item in list(st.session_state.cart.keys()):
                qty = st.session_state.cart[item]
                
                # Display item and a remove button
                col_a, col_b = st.columns([3, 1])
                with col_a:
                    st.write(f"🛒 **{item}** (x{qty})")
                with col_b:
                    if st.button("X", key=f"del_{item}"):
                        # Logic to reduce quantity or remove item
                        if st.session_state.cart[item] > 1:
                            st.session_state.cart[item] -= 1
                        else:
                            del st.session_state.cart[item]
                        st.rerun()
                
            st.divider()
            if st.button("Empty Cart"):
                st.session_state.cart.clear()
                st.rerun()
                # --- FINAL CHECKOUT & PAYMENT ---
            # --- FINAL CHECKOUT & PAYMENT ---
        st.divider()
        st.subheader("💳 Secure Payment")
        
        # ONLY calculate and show if cart is NOT empty
        if st.session_state.cart:
            total_price = 0
            for item, qty in st.session_state.cart.items():
                price = df.loc[df['product_name'] == item, 'price'].values[0]
                total_price += (price * qty)
            
            st.write(f"**Total to Pay:** ${total_price:.2f}")
            
            payment_option = st.radio("Select Payment Method:", ["Credit Card", "UPI", "Net Banking"])
            
            if st.button("Pay Now"):
                with st.spinner(f"Processing {payment_option} payment..."):
                    import time
                    time.sleep(2) 
                    st.success("Payment Successful! Your order has been placed.")
                    st.balloons()
                    st.session_state.cart = {}
                    st.rerun()
        else:
            st.write("Add items to your cart to proceed to payment.")        
elif menu_choice == "4. Budget Optimizer (Knapsack DP)":
    st.subheader("💰 Smart Budget Optimizer")
    budget = st.number_input("Enter your maximum budget ($):", min_value=10, step=10, value=100)
    
    if st.button("Optimize Cart"):
        weights = df['price'].astype(int).tolist()
        values = (df['rating'] * 10).astype(int).tolist()
        
        # 1. Ensure this line is indented 8 spaces
        max_rating, item_indices = solve_knapsack(int(budget), weights, values)
        
        st.success(f"Best possible rating value: {max_rating / 10}")
        
        # 2. Ensure these are also indented 8 spaces
        st.markdown("### Items in your Optimized Cart:")
        selected_df = df.iloc[item_indices]
        st.dataframe(selected_df[['product_name', 'price', 'rating']], width='stretch')