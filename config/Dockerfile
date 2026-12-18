FROM nginx:stable@sha256:2ece2c0e9b7e6585b9877609bb3d843d8fd336abc61a05b5b11661e313fdc442 AS nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

FROM redis:latest@sha256:e490f9a6ba3361161b216cfd6f2fc4126c6e41d63b4c3611fb36dd3f14757030 AS redis
COPY redis.conf /usr/local/etc/redis/redis.conf

# wger with settings it doesn't read from the environment; keep FROM on the same
# version as the other wger services in docker-compose.yml
FROM docker.io/wger/server:2.7.0@sha256:1c5789b93bfe5eed0b7287255782d9177027b255de2b22b59f511a693a48db04 AS web
COPY settings_fitness.py /home/wger/src/settings/fitness.py
