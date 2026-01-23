FROM nginx:alpine

# Удаляем дефолтную конфигурацию
RUN rm /etc/nginx/conf.d/default.conf

# Создаем директорию для Let's Encrypt challenge
RUN mkdir -p /var/www/certbot

# Копируем нашу конфигурацию
# По умолчанию используем HTTP конфигурацию
COPY nginx.http.conf /etc/nginx/conf.d/default.conf

# Копируем обе конфигурации для удобного переключения
COPY nginx.http.conf /etc/nginx/conf.d/nginx.http.conf
COPY nginx.https.conf /etc/nginx/conf.d/nginx.https.conf

