# Chef recipe to create a user
# File name: Nyqw5T4OUg.rb

# Create a system user
user 'myuser' do
  comment 'My System User'
  uid 1001
  gid 'users'
  home '/home/myuser'
  shell '/bin/bash'
  password '$6$...encrypted_password_hash...' # In a real scenario, this would be a proper encrypted password
  action :create
end

# Create the user's home directory
directory '/home/myuser' do
  owner 'myuser'
  group 'users'
  mode '0755'
  action :create
end