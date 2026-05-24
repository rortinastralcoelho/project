import pandas as pd
import matplotlib.pyplot as plt

def plot_search_results():
    try:
        df = pd.read_csv('benchmarking/search_benchmark_results.csv')
        plt.figure(figsize=(8, 5))
        plt.plot(df['N_Products'], df['Brute_Force_Time_sec'], label='Brute Force O(N)', marker='o')
        plt.plot(df['N_Products'], df['KD_Tree_Time_sec'], label='KD-Tree (High Dimensionality)', marker='s')
        plt.title('Search Time Complexity (384 Dimensions)')
        plt.xlabel('Number of Products (N)')
        plt.ylabel('Time (Seconds)')
        plt.legend()
        plt.grid(True)
        plt.savefig('search_graph.png')
        print("Search graph saved as 'search_graph.png'")
    except FileNotFoundError:
        print("Search CSV not found. Run search benchmark first.")

def plot_sort_results():
    try:
        df = pd.read_csv('benchmarking/sort_benchmark_results.csv')
        plt.figure(figsize=(8, 5))
        plt.plot(df['N_Products'], df['Merge_Sort_Time_sec'], label='Merge Sort O(N log N)', marker='o')
        plt.plot(df['N_Products'], df['Heap_Sort_Time_sec'], label='Heap Sort O(N log N)', marker='s')
        plt.title('Sorting Time Complexity')
        plt.xlabel('Number of Products (N)')
        plt.ylabel('Time (Seconds)')
        plt.legend()
        plt.grid(True)
        plt.savefig('sort_graph.png')
        print("Sort graph saved as 'sort_graph.png'")
    except FileNotFoundError:
        print("Sort CSV not found. Run sort benchmark first.")

if __name__ == "__main__":
    plot_search_results()
    plot_sort_results()