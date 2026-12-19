# Subnet Toolkit

A small IPv4 subnet calculator written in Python. It was built as a mini project
for the **Networking Basics** course and uses only the standard library.

## What it does

Given an address and prefix such as `192.168.10.37/24`, it prints:

- the network address and prefix
- the subnet mask and wildcard mask
- the broadcast address
- the first and last usable host addresses
- the total number of addresses and usable hosts
- whether the address is private

It can also split a network into smaller subnets with `--split`.

## Usage

```bash
python subnet.py 192.168.10.37/24
python subnet.py 192.168.10.0/24 --split 26
```

Example output:

```
Subnet information
==============================================
Address given         192.168.10.37/24
Network address       192.168.10.0
Prefix                /24
Subnet mask           255.255.255.0
Wildcard mask         0.0.0.255
Broadcast address     192.168.10.255
First usable host     192.168.10.1
Last usable host      192.168.10.254
Total addresses       256
Usable hosts          254
Private address       yes
```

## Tests

```bash
python -m unittest
```

## Screenshots

- Code: `docs/code.png`
- Output: `docs/output.png`

## Why this project

It turns the addressing and subnetting ideas from the course into a working tool:
the same calculations done by hand in the course are implemented with Python's
`ipaddress` module and checked with unit tests.
