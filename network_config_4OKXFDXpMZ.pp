class network_config {
  # Настройка сетевого интерфейса
  interface { 'eth0':
    ensure => 'up',
    ipaddress => '192.168.1.10',
    netmask => '255.255.255.0',
  }

  # Настройка шлюза по умолчанию
  route { 'default':
    gateway => '192.168.1.1',
  }

  # Настройка DNS
  file { '/etc/resolv.conf':
    content => "nameserver 8.8.8.8\nnameserver 8.8.4.4\n",
    ensure => 'file',
  }
}