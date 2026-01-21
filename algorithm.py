'''
St = Server's New Performance Score
alpha = Correction Factor (between 0 and 1)
Yt = The Actual Response Time for Last Request.
Sto = Server's Previous Score

St = alpha*Yt+(1-alpha)*Sto

---

Score = C*L
C = Active Processed Request Count on Server
L = Server's Estimated Delay Time

--

Startup Parameters

alpha = 0.25

Selection Criteria = The Server with the Lowest Latency wins.
'''

import random, time

# Current Situation ( do not using at now )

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

alpha=0.25

def simulate_response_time(server):
    """
    server = [name, active_request_count, estimated_delay]
    """
    L = server[2]
    noise = (random.random() - 0.5) * 0.1 * L 
    return L + noise

class ewma(object):
    @staticmethod
    def test(servers, situations, alpha):
        for i, server in enumerate(servers):
            L = server[2]
            Yt = simulate_response_time(server)
            Sto = situations[i][1]
            St = alpha*Yt+(1-alpha)*Sto
            situations[i][1] = St

        scores = [servers[i][1] * situations[i][1] for i in range(len(servers))]
        selected_index = scores.index(min(scores))

        servers[selected_index][1] += 1

        return servers

class compare(object):
    @staticmethod
    def compare(current_servers, situations):
        server_scores = [(server[0], situations[i][1]) for i, server in enumerate(current_servers)]
        compared_list = sorted(server_scores, key=lambda s: s[1])
        return compared_list
        

def randomTest():
    r_servers = []
    r_situations = []
    for i in range(random.randint(3, 10)):
        eph = [f"server_{i}", random.randint(0, 20), random.uniform(50.0, 500.0)]
        eph_sit = [f"server_{i}", 0]
        r_servers.append(eph)
        r_situations.append(eph_sit)
    return r_servers, r_situations

def start_test():
    total_req = random.randint(10000, 50000)
    start_time = time.time()
    r_servers, r_situations = randomTest()
    print("Initial Server Status:\n")
    for i, server in enumerate(r_servers):
        print(f"{server[0]} | Active Requests: {server[1]} | EWMA Score: {r_situations[i][1]:.2f}")
    for _ in range(total_req):
        r_servers = ewma.test(r_servers, r_situations, alpha)

    print("\nFinal Server Status:\n")
    for i, server in enumerate(r_servers):
        print(f"{server[0]} | Active Requests: {server[1]} | EWMA Score: {r_situations[i][1]:.2f}")

    finish_time = time.time()
    print("\nElapsed Time:", round(finish_time-start_time, 2), "seconds")


start_test()