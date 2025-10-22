def max_profit(values):
    def find_best(values, start, end):
        #Base case:only one day
        if start == end:
            return 0, -1, -1, values[start], start, values[start], start

        middle = (start + end) // 2

        #recursive calls
        left_profit, left_buy, left_sell, left_min, left_min_day, left_max, left_max_day = find_best(values, start, middle)
        right_profit, right_buy, right_sell, right_min, right_min_day, right_max, right_max_day = find_best(values, middle + 1, end)

        #cross profit (buy in left half, sell in right half)
        cross_profit = right_max - left_min
        if cross_profit > 0:
            cross_buy = left_min_day
            cross_sell = right_max_day
        else:
            cross_profit = 0
            cross_buy = cross_sell = -1

        #choosing best among left, right, and cross trades
        options = [
            (left_profit, left_buy, left_sell),
            (right_profit, right_buy, right_sell),
            (cross_profit, cross_buy, cross_sell)
        ]
        best_profit, best_buy, best_sell = max(options, key=lambda x: x[0])

        #updating overall minimum and maximum for current range
        if left_min <= right_min:
            min_price, min_day = left_min, left_min_day
        else:
            min_price, min_day = right_min, right_min_day

        if left_max >= right_max:
            max_price, max_day = left_max, left_max_day
        else:
            max_price, max_day = right_max, right_max_day

        return best_profit, best_buy, best_sell, min_price, min_day, max_price, max_day

    #recursive helper function
    result = find_best(values, 0, len(values) - 1)
    profit, buy_day, sell_day = result[0], result[1], result[2]

    if profit > 0:
        return f"Buy on day {buy_day + 1}, Sell on day {sell_day + 1} with profit Rs:{profit}"
    else:
        return "No trade found: Market Crashed"


#example run
prices = [9, 1, 5, 6, 8, 3, 7, 2, 4, 10]
print(max_profit(prices))
