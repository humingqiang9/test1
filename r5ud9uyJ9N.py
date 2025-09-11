import subprocess
import logging


class Puppet:
    """
    A class for configuring network settings using Puppet.

    This class provides methods to apply network configurations
    using Puppet manifests.
    """

    def __init__(self, manifest_path: str = "/etc/puppet/manifests/site.pp"):
        """
        Initializes the Puppet configurator.

        Args:
            manifest_path (str): Path to the main Puppet manifest file.
        """
        self.manifest_path = manifest_path
        self.logger = logging.getLogger(__name__)

    def apply_configuration(self) -> bool:
        """
        Applies the network configuration using the Puppet manifest.

        Returns:
            bool: True if the configuration was applied successfully, False otherwise.
        """
        try:
            # Run the puppet apply command
            result = subprocess.run(
                ["puppet", "apply", self.manifest_path],
                check=True,
                capture_output=True,
                text=True
            )
            self.logger.info("Puppet configuration applied successfully.")
            self.logger.debug(f"STDOUT: {result.stdout}")
            return True
        except subprocess.CalledProcessError as e:
            self.logger.error(f"Failed to apply Puppet configuration: {e}")
            self.logger.error(f"STDERR: {e.stderr}")
            return False
        except FileNotFoundError:
            self.logger.error("Puppet executable not found. Please ensure Puppet is installed.")
            return False

    def set_manifest_path(self, new_path: str) -> None:
        """
        Sets a new path for the Puppet manifest file.

        Args:
            new_path (str): The new path to the manifest file.
        """
        self.manifest_path = new_path
        self.logger.info(f"Manifest path updated to: {new_path}")


# Example usage:
# if __name__ == "__main__":
#     # Configure logging
#     logging.basicConfig(level=logging.INFO)
#
#     # Create a Puppet instance
#     puppet_configurator = Puppet("/path/to/your/manifest.pp")
#
#     # Apply the configuration
#     success = puppet_configurator.apply_configuration()
#
#     if success:
#         print("Network configuration applied successfully.")
#     else:
#         print("Failed to apply network configuration.")