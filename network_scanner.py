import argparse
import socket

parser = argparse.ArgumentParser(description='TCP Scanner', usage='tcp_client.py [TARGET_HOST] -p [TARGET_PORT]')
parser.add_argument('target_host', type=str, metavar='TARGET HOST', help='Specify the target host (domain or IP)')
parser.add_argument('-p', type=str, required=True, metavar='TARGET PORTS', help='Specify the target port(s)')

args = parser.parse_args()

args.p = args.p.split(",")

print(f"Target host: {args.target_host}, Target port: {args.p}")