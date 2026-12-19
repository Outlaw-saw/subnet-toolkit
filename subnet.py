#!/usr/bin/env python3
"""A small IPv4 subnet calculator for the Networking Basics mini project."""

import argparse
import ipaddress


def subnet_info(cidr):
    """Return useful details about an IPv4 network written as address/prefix."""
    try:
        interface = ipaddress.ip_interface(cidr)
    except ValueError as error:
        raise ValueError(f"Invalid IPv4 address or prefix: {cidr}") from error

    if interface.version != 4:
        raise ValueError("This tool only supports IPv4.")

    network = interface.network
    prefix = network.prefixlen
    total = network.num_addresses

    if prefix <= 30:
        usable = max(total - 2, 0)
        first_host = network.network_address + 1
        last_host = network.broadcast_address - 1
    elif prefix == 31:
        usable = 2
        first_host = network.network_address
        last_host = network.broadcast_address
    else:
        usable = 1
        first_host = network.network_address
        last_host = network.network_address

    return {
        "input": str(interface),
        "network": str(network.network_address),
        "prefix": prefix,
        "netmask": str(network.netmask),
        "wildcard": str(network.hostmask),
        "broadcast": str(network.broadcast_address),
        "first_host": str(first_host),
        "last_host": str(last_host),
        "total_addresses": total,
        "usable_hosts": usable,
        "is_private": network.is_private,
    }


def split_subnets(cidr, new_prefix):
    """Split a network into smaller networks of new_prefix length."""
    network = ipaddress.ip_network(cidr, strict=False)

    if new_prefix <= network.prefixlen:
        raise ValueError("The new prefix must be longer than the original prefix.")
    if new_prefix > 32:
        raise ValueError("An IPv4 prefix cannot be longer than /32.")

    return list(network.subnets(new_prefix=new_prefix))


def print_info(info):
    rows = [
        ("Address given", info["input"]),
        ("Network address", info["network"]),
        ("Prefix", f"/{info['prefix']}"),
        ("Subnet mask", info["netmask"]),
        ("Wildcard mask", info["wildcard"]),
        ("Broadcast address", info["broadcast"]),
        ("First usable host", info["first_host"]),
        ("Last usable host", info["last_host"]),
        ("Total addresses", info["total_addresses"]),
        ("Usable hosts", info["usable_hosts"]),
        ("Private address", "yes" if info["is_private"] else "no"),
    ]

    print("Subnet information")
    print("=" * 46)
    for label, value in rows:
        print(f"{label:<22}{value}")


def main():
    parser = argparse.ArgumentParser(
        description="Calculate details for an IPv4 subnet, or split it into smaller subnets."
    )
    parser.add_argument("cidr", help="IPv4 address with prefix, e.g. 192.168.10.37/24")
    parser.add_argument(
        "--split",
        type=int,
        metavar="PREFIX",
        help="split the network into subnets of this prefix length, e.g. --split 26"
    )
    args = parser.parse_args()

    try:
        info = subnet_info(args.cidr)
        print_info(info)

        if args.split is not None:
            subnets = split_subnets(args.cidr, args.split)
            print()
            print(f"Split into /{args.split} ({len(subnets)} subnets)")
            print("=" * 46)
            for number, subnet in enumerate(subnets, start=1):
                hosts = list(subnet.hosts()) if subnet.prefixlen <= 30 else []
                if hosts:
                    host_range = f"{hosts[0]} - {hosts[-1]}"
                else:
                    host_range = "no usable host range"
                print(
                    f"{number:>2}. {str(subnet):<20} "
                    f"broadcast {str(subnet.broadcast_address):<16} hosts {host_range}"
                )
    except ValueError as error:
        print(f"Error: {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
