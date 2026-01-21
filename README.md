# Server Load Balancing Simulation Using EWMA

## Overview

This Python script simulates a **server load balancing** algorithm using **EWMA (Exponentially Weighted Moving Average)** to estimate server latency and intelligently distribute requests. The goal is to select the server with the **lowest expected latency** for incoming requests.

The simulation models multiple servers with varying active request counts and estimated delays, and dynamically updates server performance scores after each request.

---

## How It Works

### 1. EWMA Score Calculation

The **EWMA formula** is used to calculate a server's new performance score ($S_t$) based on the last measured response time ($Y_t$) and the previous score ($S_{t-1}$):

$$
S_t = \alpha \cdot Y_t + (1 - \alpha) \cdot S_{t-1}
$$

* $S_t$ → Server’s new performance score
* $S_{t-1}$ → Server’s previous performance score
* $Y_t$ → Actual response time of the last request
* $\alpha$ → Smoothing factor between 0 and 1

This ensures that recent server performance has more influence while still considering historical behavior.

---

### 2. Server Selection Score

Each server is assigned a **score** based on its **active requests (`C`)** and **EWMA latency (`L`)**:

```
Score = C * L
```

* `C` → Number of active requests currently on the server
* `L` → Server’s estimated delay (EWMA score)

The server with the **lowest score** is selected to handle the next request. After selection, the active request count of the chosen server increases by 1.

---

### 3. Simulation Flow

1. Randomly generate a set of servers, each with:

   * Name
   * Random initial active request count
   * Random estimated delay

2. Initialize **situations** with EWMA scores set to 0 for all servers.

3. For a large number of requests (10,000–50,000):

   * Calculate the **simulated response time** for each server (including small random noise).
   * Update the **EWMA score** for each server.
   * Calculate the **selection score** for each server.
   * Assign the request to the server with the lowest score and increment its active requests.

4. At the end, print the final server status with updated **active requests** and **EWMA scores**.

---

### 4. Classes and Functions

* **`simulate_response_time(server)`** → Simulates actual server response time with slight randomness.
* **`ewma.test(servers, situations, alpha)`** → Updates EWMA scores and selects a server for a request.
* **`compare.compare(current_servers, situations)`** → Sorts servers by their EWMA scores for comparison purposes.
* **`randomTest()`** → Generates a random test setup with servers and initial situations.
* **`start_test()`** → Runs the full simulation and prints initial and final server states.

---

### 5. Purpose

The algorithm is a **simple server load balancer simulation** that:

* Estimates server latency using EWMA.
* Dynamically balances requests to minimize overall delay.
* Demonstrates how to combine **historical performance** and **current load** in server selection.

It can be adapted for real-world server management, testing load balancing strategies, or studying performance under varying conditions.
