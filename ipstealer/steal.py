import requests
import socket

webhook_url ="" # <- YOUR WEBHOOK


def get_local_ip():
    try:
        return socket.gethostbyname(socket.gethostname())
    except:
        return "Unknown"


def get_hostname():
    try:
        return socket.gethostname()
    except:
        return "Unknown"


def collect_data():
    return {
        "Hostname": get_hostname(),
        "Local IP": get_local_ip()
    }


def send_webhook(data):
    message = {
        "content": f"""
        
Hostname:
{data['Hostname']}

Local IP:
{data['Local IP']}
"""
    }

    requests.post(webhook_url, json=message)


data = collect_data()
send_webhook(data)