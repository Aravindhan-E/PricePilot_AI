def calculate_profit(cost_price, current_price):
    profit = current_price - cost_price
    return profit

def suggest_price(cost_price, current_price, stock_left, competitor_price, avg_daily_sales):
    if stock_left <= 10 and avg_daily_sales >= 10:
        suggested = round(current_price * 1.05)
        reason = "Low stock and high demand: increase price by 5%"
    elif current_price > competitor_price:
        suggested = competitor_price
        reason = "Priced higher than competitor: match competitor price"
    elif current_price<competitor_price and stock_left>20:
        suggested = round(current_price * 1.03)
        reason = "Cheaper than competitor with high stock: increase price by 3%"
    else:
        suggested = current_price
        reason = "Keep current price"

    if suggested < cost_price:
        suggested = cost_price
        reason = "Adjusted to cost price to avoid loss"

    return suggested, reason


# # Quick test using Samsung Galaxy S24 (P001)
# s24_profit = calculate_profit(24000, 30000)
# new_price, reason = suggest_price(24000, 30000, 12, 28500, 7.286)
#
# print("Samsung Galaxy S24 profit per unit:", s24_profit)
# print("Suggested price:", new_price)
# print("Reason:", reason)
