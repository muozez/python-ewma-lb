# EWMA Server Selection Algorithm

This Python code uses the **EWMA (Exponentially Weighted Moving Average)** method to select the server with the **lowest latency** among multiple servers.

## Formulas Used

1. **Server Performance Score (EWMA)**

[
St = \alpha \cdot Yt + (1-\alpha) \cdot Sto
]

* `St` → Server's new performance score
* `Sto` → Server's previous score (`C*L`)
* `Yt` → Actual response time for the last request (`L`)
* `alpha` → Correction factor (between 0–1, default: 0.25)

2. **Server Score Calculation**

[
Score = C \cdot L
]

* `C` → Active processed request count on the server
* `L` → Server's estimated delay time

## Algorithm Logic

1. Using the current server state (`C` and `L`), **EWMA** is applied to calculate new performance scores (`St`).
2. **Selection criteria:** the server with the lowest latency is chosen.
3. The selected server's active request count (`C`) is incremented by 1.
4. This process repeats for all requests (`total_req`).

## Classes and Functions

* `ewma.test(servers, situations, alpha)`
  Updates server performance scores and selects the optimal server.

* `compare.compare(current_req, total_req, current_servers, situations)`
  Sorts servers by scores and returns a comparison list.

* `randomTest()`
  Generates random server and state data for testing.

## Example Startup Values

```python
alpha = 0.25
servers = [
    ["server_alpha", 12, 45.0],
    ["server_beta", 4, 150.0],
    ["server_gamma", 2, 350.0]
]
situations = [
    ["server_alpha", 0],
    ["server_beta", 0],
    ["server_gamma", 0]
]
```

## Output

* Ranking of selected servers with performance scores.
* Processing time (`Elapsed Time`).