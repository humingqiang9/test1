#
# Cookbook:: default
# Recipe:: nginx_install
#
# Copyright:: 2025, The Authors, All Rights Reserved.

# Установка веб-сервера Nginx
package 'nginx' do
  action :install
end

# Запуск и включение сервиса Nginx
service 'nginx' do
  action [:enable, :start]
end