import dns
import dns.resolver 
import socket as s

def ReverseDNS(ip):
    try:
        result = s.gethostbyaddr(ip)
        #implementing and detecting the active port number.
        return [result[0]]+result[1]
    except s.herror:
        return None

def DNSRequest(domain):
    ips = []
    try:
        result = dns.resolver.resolve(domain)
        if result:
            print(domain)
            for answer in result:
                print(answer)
                print("Domain Names: %s" % ReverseDNS(answer.to_text()))
    except (dns.resolver.NXDOMAIN, dns.exception.Timeout):
        return []
    return ips

def SubdomainSearch(domain, dictionary,nums):
    successes = []
    for word in dictionary:
        subdomain = word+"."+domain #subdomain = www.google.com, mail.google.com // domain = www.google.com
        DNSRequest(subdomain)
        if nums:
            for i in range(0,5):
                s = word+str(i)+"."+domain
                DNSRequest(s)

domain = "google.com" 
d = "subdomains.txt"
dictionary = []
with open(d,"r") as f:
    dictionary = f.read().splitlines()
SubdomainSearch(domain,dictionary,True)