# Chef recipe to create a user
# This recipe creates a user with specified attributes

user 'my_user' do
  comment 'My User'
  uid 1001
  gid 1001
  home '/home/my_user'
  shell '/bin/bash'
  password '$1$xyz$wz3v2wCRzVNjuzy/Jbn1B/' # Example encrypted password
  action :create
end