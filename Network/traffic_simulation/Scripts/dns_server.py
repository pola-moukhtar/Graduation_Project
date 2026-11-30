from dnslib import DNSRecord, RR, A, QTYPE
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("10.0.0.2", 53))

print("DNS Server running on 10.0.0.2:53")

while True:
    data, address = server.recvfrom(512)

    try:
        request = DNSRecord.parse(data)
        reply = request.reply()

        for question in request.questions:
            domain = str(question.qname)

            if question.qtype == QTYPE.A:
                reply.add_answer(
                    RR(domain, QTYPE.A, rdata=A("10.0.0.2"), ttl=60)
                )

        server.sendto(reply.pack(), address)
        print("DNS request:", domain, "from", address)

    except Exception as error:
        print("Error:", error)
