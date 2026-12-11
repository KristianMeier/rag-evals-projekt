# 1. Byg Angular-siden
FROM node:24-alpine AS bygning
WORKDIR /src
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npx ng build

# 2. Server den færdige side med nginx. /api/... sendes videre til backenden (se nginx.conf)
FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=bygning /src/dist/frontend/browser /usr/share/nginx/html
