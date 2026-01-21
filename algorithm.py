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

# Current Situation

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

class ewma(object):
    @staticmethod
    def test(servers, situations, alpha):
        for server in servers:
            C = server[1]
            L = server[2]
            Sto = server[1]*server[2]
            St = alpha*server[2]+(1-alpha)*Sto
            index = servers.index(server)
            situations[index][1] = St

        selected = min(situations, key=lambda s: s[1])

        servers[situations.index(selected)][1] += 1
        servers[situations.index(selected)][2] = selected[1] / servers[situations.index(selected)][1]

        current_servers = servers.copy()
        return current_servers

class compare(object):
    @staticmethod
    def compare(current_req, total_req, current_servers):
        compared_list = sorted(current_servers, key=lambda s: s[0])
        return compared_list
        


print(ewma.test(servers, situations, alpha))

total_req = 100

for current_req in range(total_req):
    current_servers = ewma.test(servers, situations, alpha)
    compared = compare.compare(current_req, total_req, current_servers)

print(compared)
