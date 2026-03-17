import psutil

def monitor_connections():

    con=[]

    for c in psutil.net_connections():

        if c.raddr:

            con.append({
                "ip":c.raddr.ip,
                "port":c.raddr.port
            })

    return con