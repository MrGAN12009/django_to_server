# 📝 Шпаргалка команд

## 🚀 Запуск проекта

```bash
# Первый запуск (сборка)
docker-compose up --build

# Запуск в фоновом режиме
docker-compose up -d

# Остановка
docker-compose down

# Перезапуск
docker-compose restart

# Пересборка и запуск
docker-compose up --build -d

# Остановка и удаление всех контейнеров + volumes
docker-compose down -v
```

## 📊 Мониторинг

```bash
# Посмотреть запущенные контейнеры
docker ps

# Логи всех сервисов
docker-compose logs -f

# Логи конкретного сервиса
docker-compose logs -f web
docker-compose logs -f nginx
docker-compose logs -f certbot

# Последние 100 строк логов
docker-compose logs --tail=100 web

# Статус контейнеров
docker-compose ps
```

## 🔧 Django команды

```bash
# Миграции
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate

# Суперпользователь
docker-compose exec web python manage.py createsuperuser

# Собрать статику
docker-compose exec web python manage.py collectstatic --noinput

# Django shell
docker-compose exec web python manage.py shell

# Создать новое приложение
docker-compose exec web python manage.py startapp myapp

# Запустить тесты
docker-compose exec web python manage.py test
```

## 🔒 SSL / Certbot

```bash
# Получить SSL сертификат
docker-compose run --rm certbot certonly --webroot \
    --webroot-path=/var/www/certbot \
    --email your-email@example.com \
    --agree-tos \
    -d yourdomain.com \
    -d www.yourdomain.com

# Тестовый запуск (dry-run)
docker-compose run --rm certbot certonly --webroot \
    --webroot-path=/var/www/certbot \
    --email your-email@example.com \
    --agree-tos \
    --dry-run \
    -d yourdomain.com

# Проверить статус сертификатов
docker-compose run --rm certbot certificates

# Обновить сертификаты вручную
docker-compose run --rm certbot renew

# Проверить сертификаты на файловой системе
ls -la ./certbot/conf/live/yourdomain.com/
```

## 🌐 Nginx

```bash
# Проверить конфигурацию Nginx
docker-compose exec nginx nginx -t

# Перезагрузить Nginx (без перезапуска контейнера)
docker-compose exec nginx nginx -s reload

# Пересоздать контейнер Nginx
docker-compose up -d --force-recreate nginx

# Посмотреть логи Nginx
docker-compose logs -f nginx

# Посмотреть логи на файловой системе
tail -f nginx/logs/access.log
tail -f nginx/logs/error.log
```

## 🗄️ База данных

```bash
# Зайти в SQLite
docker-compose exec web python manage.py dbshell

# Сделать резервную копию
docker-compose exec web python manage.py dumpdata > backup.json

# Восстановить из резервной копии
docker-compose exec web python manage.py loaddata backup.json

# Сбросить базу данных (ОСТОРОЖНО!)
docker-compose exec web python manage.py flush
```

## 📂 Файловая система

```bash
# Зайти в контейнер
docker-compose exec web bash
docker-compose exec nginx sh

# Скопировать файл из контейнера
docker cp django_shop:/app/db.sqlite3 ./backup.db

# Скопировать файл в контейнер
docker cp ./local_file.txt django_shop:/app/

# Посмотреть размер образов
docker images

# Очистить неиспользуемые образы
docker image prune -a

# Посмотреть использование диска Docker
docker system df

# Полная очистка (ОСТОРОЖНО!)
docker system prune -a --volumes
```

## 🔍 Отладка

```bash
# Посмотреть переменные окружения в контейнере
docker-compose exec web env

# Выполнить произвольную команду
docker-compose exec web ls -la /app/staticfiles/

# Проверить доступность портов
netstat -tuln | grep 80
netstat -tuln | grep 443

# Проверить DNS
nslookup yourdomain.com
dig yourdomain.com

# Проверить SSL сертификат
openssl s_client -connect yourdomain.com:443 -servername yourdomain.com
```

## 🔄 Обновление проекта

```bash
# Обновить код с Git
git pull

# Остановить контейнеры
docker-compose down

# Пересобрать и запустить
docker-compose up --build -d

# Применить миграции (если есть)
docker-compose exec web python manage.py migrate

# Собрать статику
docker-compose exec web python manage.py collectstatic --noinput
```

## 🧹 Очистка

```bash
# Удалить все контейнеры проекта
docker-compose down

# Удалить контейнеры и volumes
docker-compose down -v

# Удалить образы
docker rmi django_to_server-web
docker rmi django_to_server-nginx

# Очистить логи Nginx
> nginx/logs/access.log
> nginx/logs/error.log

# Удалить статику (будет пересоздана при collectstatic)
rm -rf staticfiles/*
```

## 🎯 Production чеклист

```bash
# 1. Проверить переменные окружения
echo "DEBUG=False" >> .env
echo "SECRET_KEY=ваш-секретный-ключ" >> .env

# 2. Собрать статику
docker-compose exec web python manage.py collectstatic --noinput

# 3. Применить миграции
docker-compose exec web python manage.py migrate

# 4. Проверить HTTPS
curl -I https://yourdomain.com

# 5. Проверить редирект HTTP -> HTTPS
curl -I http://yourdomain.com

# 6. Проверить SSL рейтинг
# https://www.ssllabs.com/ssltest/

# 7. Проверить логи на ошибки
docker-compose logs --tail=100
```

## 🆘 Быстрое решение проблем

```bash
# Проблема: Контейнеры не запускаются
docker-compose logs -f
docker-compose down
docker-compose up --build -d

# Проблема: Статика не загружается
docker-compose exec web python manage.py collectstatic --noinput
docker-compose restart nginx

# Проблема: Изменения не применяются
docker-compose down
docker-compose build --no-cache
docker-compose up -d

# Проблема: Порт занят
sudo lsof -i :80
sudo lsof -i :443
# Затем убить процесс: sudo kill -9 <PID>

# Проблема: Нет места на диске
docker system prune -a
docker volume prune
```

---

**💡 Совет**: Сохраните этот файл для быстрого доступа к командам!

