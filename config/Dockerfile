FROM nginx:stable AS nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

FROM redis:latest@sha256:388ac71aef2483ab383a2efe3dfc8bbb1f746339e5239382969b35070b73d00b AS redis
COPY redis.conf /usr/local/etc/redis/redis.conf