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

import copy, random, time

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
    C = server[1]
    L = server[2]
    noise = random.uniform(-0.1*L, 0.1*L)
    return L * (1 + 0.05 * C) + noise

class ewma(object):
    @staticmethod
    def test(servers, situations, alpha):
        for server in servers:
            C = server[1]
            L = server[2]
            Yt = simulate_response_time(server)
            index = servers.index(server)
            Sto = situations[index][1]
            St = alpha*Yt+(1-alpha)*Sto
            situations[index][1] = St

        selected = min(situations, key=lambda s: s[1])

        servers[situations.index(selected)][1] += 1

        return copy.deepcopy(servers)

class compare(object):
    @staticmethod
    def compare(current_req, total_req, current_servers, situations):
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
    total_req = random.randint(100000, 500000)
    start_time = time.time()
    r_servers, r_situations = randomTest()
    for current_req in range(total_req):
        current_servers = ewma.test(r_servers, r_situations, alpha)
        compared = compare.compare(current_req, total_req, current_servers, r_situations)
        finish_time = time.time()

    print(compared, '\n')
    print("Elapsed Time : ", round(finish_time-start_time, 2), "second")

start_test()