# Build React app
FROM node:20-alpine AS builder
WORKDIR /app
COPY app/package.json app/package-lock.json* ./
RUN npm i
COPY app/ .
RUN npm run build

# Nginx to serve + proxy
FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=builder /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx","-g","daemon off;"]