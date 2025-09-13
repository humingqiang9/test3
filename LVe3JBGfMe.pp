# Puppet manifest to install Apache web server
# File: LVe3JBGfMe.pp

class apache_install {
  # Ensure Apache package is installed
  package { 'apache2':
    ensure => installed,
  }

  # Ensure Apache service is running and enabled
  service { 'apache2':
    ensure     => running,
    enable     => true,
    hasrestart => true,
    hasstatus  => true,
    require    => Package['apache2'],
  }
}

# Apply the apache_install class
class { 'apache_install': }