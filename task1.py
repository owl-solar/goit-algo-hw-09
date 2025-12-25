import timeit
from typing import Dict, List

COINS = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount: int) -> Dict[str, int]:
    """
    Find coins using greedy algorithm.
    This algorithm always selects the largest coin that doesn't exceed
    the remaining amount.
    """
    if isinstance(amount, bool) or not isinstance(amount, int):
        print(f"Wrong data {amount}, input must be an integer")
        return {}
    if amount <= 0:
        print("Wrong input data: value must be positive")
        return {}
    
    result = {str(key): 0 for key in COINS}
    temp_amount = amount
    
    for item in COINS:
        if temp_amount >= item:
            count = temp_amount // item
            result[str(item)] = count
            temp_amount %= item
            
    return {k: v for k, v in result.items() if v > 0}


def find_min_coins(amount: int) -> Dict[str, int]:
    """
    Find the minimum number of coins using dynamic programming.
    This algorithm uses dynamic programming to find the minimum
    number of coins for any value to exchange.
    """
    if isinstance(amount, bool) or not isinstance(amount, int):
        print(f"Wrong data {amount}, input must be an integer")
        return {}
    if amount <= 0:
        print("Wrong input data: value must be positive")
        return {}

    dp_table = [float('inf')] * (amount + 1)
    dp_table[0] = 0 

    coin_used = [-1] * (amount + 1)

    for current in range(1, amount + 1):
        for coin in COINS:
            if coin <= current:
                if dp_table[current - coin] + 1 < dp_table[current]:
                    dp_table[current] = dp_table[current - coin] + 1
                    coin_used[current] = coin

    if dp_table[amount] == float('inf'):
        return {}

    result = {}
    current = amount
    while current > 0:
        coin = coin_used[current]
        result[str(coin)] = result.get(str(coin), 0) + 1
        current -= coin

    return result


def time_comparison():
    """
    Compare execution times of greedy vs dynamic programming approaches.
    """
    print("\n" + "="*60)
    print(f"{'AMOUNT':<10} | {'GREEDY (s)':<15} | {'DP (s)':<15} | {'RATIO'}")
    print("-"*60)

    # Test values of different sizes to show growth
    test_values = [100, 1000, 5000, 10000]

    for test_val in test_values:
        # We use a small number of repetitions for large DP values to avoid long waits
        # but 100 is enough to see the trend
        n_runs = 100
        
        greedy_time = timeit.timeit(lambda: find_coins_greedy(test_val), number=n_runs)
        dp_time = timeit.timeit(lambda: find_min_coins(test_val), number=n_runs)

        ratio = dp_time / greedy_time
        print(f"{test_val:<10} | {greedy_time:<15.6f} | {dp_time:<15.6f} | DP is {ratio:.1f}x slower")

    print("="*60)


def usage_example(data: List[int]) -> None:
    """Perform algorithms testing with user friendly output"""
    print("ALGORITHM RESULTS PREVIEW:")
    funcs = {"greedy": find_coins_greedy, "dynamic": find_min_coins}
    for val in data:
        print(f"\nTarget Amount: {val}")
        for name, func in funcs.items():
            result = func(val)
            if not result:
                continue
            coins_count = sum(result.values())
            print(f"  [{name:7}] Total coins: {coins_count} | Breakdown: {result}")

    time_comparison()


if __name__ == "__main__":
    # 10.5 is included to test validation logic
    usage_example([113, 999, 10.5])