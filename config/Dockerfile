FROM nginx:stable AS nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

FROM redis:latest@sha256:e490f9a6ba3361161b216cfd6f2fc4126c6e41d63b4c3611fb36dd3f14757030 AS redis
COPY redis.conf /usr/local/etc/redis/redis.conf