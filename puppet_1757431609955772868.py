class Puppet:
    """
    A class for configuring network settings.
    """

    def __init__(self, hostname: str, ip_address: str, subnet_mask: str, gateway: str):
        """
        Initializes the Puppet with network configuration details.

        Args:
            hostname (str): The hostname of the device.
            ip_address (str): The IP address of the device.
            subnet_mask (str): The subnet mask for the network.
            gateway (str): The default gateway IP address.
        """
        self.hostname = hostname
        self.ip_address = ip_address
        self.subnet_mask = subnet_mask
        self.gateway = gateway

    def set_network_config(self):
        """
        Simulates setting the network configuration.
        In a real-world scenario, this might involve writing to system files
        or calling system commands.
        """
        print(f"Setting network configuration for {self.hostname}")
        print(f"IP Address: {self.ip_address}")
        print(f"Subnet Mask: {self.subnet_mask}")
        print(f"Gateway: {self.gateway}")
        # Simulate successful configuration
        return True

    def get_network_config(self) -> dict:
        """
        Returns the current network configuration as a dictionary.

        Returns:
            dict: A dictionary containing hostname, ip_address, subnet_mask, and gateway.
        """
        return {
            "hostname": self.hostname,
            "ip_address": self.ip_address,
            "subnet_mask": self.subnet_mask,
            "gateway": self.gateway
        }

    def __str__(self) -> str:
        """
        Returns a string representation of the Puppet's network configuration.
        """
        config = self.get_network_config()
        return (f"Puppet Configuration:\n"
                f"  Hostname: {config['hostname']}\n"
                f"  IP Address: {config['ip_address']}\n"
                f"  Subnet Mask: {config['subnet_mask']}\n"
                f"  Gateway: {config['gateway']}")

# Example usage:
# if __name__ == "__main__":
#     puppet = Puppet("myhost", "192.168.1.10", "255.255.255.0", "192.168.1.1")
#     puppet.set_network_config()
#     print(puppet)