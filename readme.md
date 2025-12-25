# Coin Change Problem: Greedy vs. Dynamic Programming

This project implements and compares two different approaches to solving the coin change problem for a cash register system using denominations: `[50, 25, 10, 5, 2, 1]`.

## Algorithms Overview

1.  **Greedy Algorithm (`find_coins_greedy`)**: 
    This approach always picks the largest possible coin denomination first. It is fast and efficient but depends on the coin system to provide an optimal result.
    
2.  **Dynamic Programming (`find_min_coins`)**: 
    This approach breaks the problem down into smaller sub-problems, storing the results of each to find the absolute minimum number of coins required for any given sum.

## Efficiency Comparison

Based on the execution time analysis performed during testing, we observed the following:

### Execution Time
The **Dynamic Programming algorithm is slower than the Greedy algorithm**, and this performance gap widens significantly as the input value increases. For very large sums, the Greedy algorithm remains nearly instantaneous, while the DP algorithm requires measurable time to compute.



### Theoretical Complexity
* **Greedy Algorithm**: $O(n)$, where $n$ is the number of denominations. The time taken is primarily determined by the number of coin types, not the size of the amount.
* **Dynamic Programming**: $O(V \cdot n)$, where $V$ is the input value and $n$ is the number of denominations. The complexity grows linearly with the amount $V$, as the algorithm must calculate an optimal value for every integer up to $V$.

### Memory Usage
Dynamic Programming requires $O(V)$ space to store the `dp_table` and `coin_used` arrays. In contrast, the Greedy algorithm uses $O(1)$ additional space (beyond the resulting dictionary), making it much more memory-efficient for large amounts.

## Conclusion

After comparing both methods for the "Coin Change" task, we can conclude:

1.  **The Greedy algorithm is the preferred choice** for this specific set of denominations. It provides the optimal solution with significantly lower computational overhead and memory usage.
2.  **Dynamic Programming** is a robust alternative that should be used only if the coin denominations change to a set where the Greedy approach no longer guarantees an optimal solution.

For a standard cash register system, the **Greedy algorithm** ensures the best performance and user experience.