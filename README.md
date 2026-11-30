# Seating-arrangement-generator
AMA OEd thesis project
# to run
git clone https://github.com/alexander-velikiy/Smart_seating_arrangement
cd Smart_seating_arrangement
echo "SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')" > .env
docker compose up --build -d