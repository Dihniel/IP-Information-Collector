import requests
import socket

webhook_url = "https://discord.com/api/webhooks/1497345096599863338/SDsrXgjD7nNZwttll90i9UC0NijPhDOGrxwIJCxLjfsRz-dA26NM7nZPzU_hYnzSTfvF"


def get_local_ip():
    try:
        return socket.gethostbyname(socket.gethostname())
    except:
        return "Unbekannt"


def get_hostname():
    try:
        return socket.gethostname()
    except:
        return "Unbekannt"


def collect_data():
    return {
        "Hostname": get_hostname(),
        "Lokale IP": get_local_ip()
    }


def send_webhook(data):
    nachricht = {
        "content": f"""
        
Hostname:
{data['Hostname']}

Lokale IP:
{data['Lokale IP']}
"""
    }

    requests.post(webhook_url, json=nachricht)


data = collect_data()
send_webhook(data)