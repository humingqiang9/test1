# Apache Installation Manifest
# This manifest installs and configures Apache web server

class apache_install {
  # Install Apache package
  package { 'httpd':
    ensure => installed,
  }

  # Enable and start Apache service
  service { 'httpd':
    ensure => running,
    enable => true,
    require => Package['httpd'],
  }
}

# Apply the apache_install class
include apache_install