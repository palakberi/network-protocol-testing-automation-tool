from port_scanner import check_port
from http_tester import test_http
from logger import log_result

def test_host(host):

    print("\nTesting host:", host)

    port80=check_port(host,80)
    port443=check_port(host,443)

    print("Port 80 open:", port80)
    print("Port 443 open:", port443)

    status, latency=test_http(host)

    print("HTTP Status:", status)
    print("Response Time:", latency)

    log_result(
        f"{host} | Port80:{port80} | Port443:{port443} | HTTP:{status} | Latency:{latency}"
    )


def load_hosts():
    hosts=[]

    with open("hosts.txt","r") as f:

        for line in f:
            hosts.append(line.strip())

    return hosts


def main():
    hosts=load_hosts()

    for host in hosts:
        test_host(host)


if __name__ == "__main__":
    main()