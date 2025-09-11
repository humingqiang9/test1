# Generate a random filename
random_name=$(cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 10 | head -n 1)
echo "current_time_${random_name}.cr"