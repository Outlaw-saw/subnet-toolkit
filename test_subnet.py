import unittest

from subnet import split_subnets, subnet_info


class SubnetInfoTests(unittest.TestCase):
    def test_slash_24(self):
        info = subnet_info("192.168.10.37/24")
        self.assertEqual(info["network"], "192.168.10.0")
        self.assertEqual(info["broadcast"], "192.168.10.255")
        self.assertEqual(info["netmask"], "255.255.255.0")
        self.assertEqual(info["wildcard"], "0.0.0.255")
        self.assertEqual(info["first_host"], "192.168.10.1")
        self.assertEqual(info["last_host"], "192.168.10.254")
        self.assertEqual(info["total_addresses"], 256)
        self.assertEqual(info["usable_hosts"], 254)

    def test_slash_30(self):
        info = subnet_info("10.0.0.5/30")
        self.assertEqual(info["network"], "10.0.0.4")
        self.assertEqual(info["broadcast"], "10.0.0.7")
        self.assertEqual(info["usable_hosts"], 2)
        self.assertEqual(info["first_host"], "10.0.0.5")
        self.assertEqual(info["last_host"], "10.0.0.6")

    def test_slash_31_and_32(self):
        info31 = subnet_info("10.0.0.0/31")
        self.assertEqual(info31["usable_hosts"], 2)
        info32 = subnet_info("10.0.0.1/32")
        self.assertEqual(info32["usable_hosts"], 1)
        self.assertEqual(info32["first_host"], "10.0.0.1")

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            subnet_info("not-an-ip/24")
        with self.assertRaises(ValueError):
            subnet_info("192.168.0.1/40")

    def test_split(self):
        subnets = split_subnets("192.168.10.0/24", 26)
        self.assertEqual(len(subnets), 4)
        self.assertEqual(str(subnets[0]), "192.168.10.0/26")
        self.assertEqual(str(subnets[-1]), "192.168.10.192/26")

    def test_split_requires_longer_prefix(self):
        with self.assertRaises(ValueError):
            split_subnets("192.168.10.0/24", 24)
        with self.assertRaises(ValueError):
            split_subnets("192.168.10.0/24", 33)


if __name__ == "__main__":
    unittest.main()
