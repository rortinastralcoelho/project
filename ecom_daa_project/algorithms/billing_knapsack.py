def optimize_budget(wishlist, max_budget):
    n = len(wishlist)
    budget = int(max_budget) 
    
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        item = wishlist[i - 1]
        price = int(item['price'])
        rating = item['rating']
        
        for w in range(1, budget + 1):
            if price <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - price] + rating)
            else:
                dp[i][w] = dp[i - 1][w]

    max_value = dp[n][budget]
    selected_items = []
    w = budget
    
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(wishlist[i - 1])
            w -= int(wishlist[i - 1]['price'])

    return {
        "max_rating_achieved": max_value,
        "total_spent": budget - w,
        "selected_items": selected_items
    }

