# 🛒 Django Shop - E-commerce проект с Docker и HTTPS

Полноценный интернет-магазин на Django с поддержкой Docker, Nginx и автоматическим SSL сертификатом от Let's Encrypt.

## Добавим в слующих обновлениях:

- Автообновление SSL
- Favicon Для всех типов устройств
- Logging полный
- Смена Sqlite3 на postgers

## ✨ Возможности

- 🐳 **Docker** - полная контейнеризация приложения
- 🔒 **HTTPS** - автоматическое получение SSL сертификатов от Let's Encrypt
- 🚀 **Nginx** - высокопроизводительный веб-сервер для статики и проксирования
- 🎨 **WhiteNoise** - эффективная раздача статических файлов
- 📦 **Gunicorn** - production-ready WSGI сервер
- 🔄 **Auto-renew SSL** - автоматическое обновление сертификатов

## 📁 Структура проекта

```
django_to_server/
├── shop/                      # Django приложение магазина
│   ├── models.py             # Модели данных
│   ├── views.py              # Представления
│   └── urls.py               # URL маршруты
├── shop_proj/                # Настройки Django проекта
│   ├── settings.py           # Основные настройки
│   ├── urls.py               # Главные URL
│   └── wsgi.py               # WSGI конфигурация
├── templates/                # HTML шаблоны
├── static/                   # Статические файлы (CSS, JS, изображения)
├── media/                    # Загруженные пользователями файлы
├── nginx/                    # Конфигурация Nginx
│   ├── nginx.http.conf       # HTTP конфигурация
│   ├── nginx.https.conf      # HTTPS конфигурация
│   ├── Dockerfile            # Docker образ для Nginx
│   └── logs/                 # Логи Nginx
├── certbot/                  # SSL сертификаты Let's Encrypt
│   ├── conf/                 # Конфигурация и сертификаты
│   └── www/                  # ACME challenge файлы
├── Dockerfile                # Docker образ для Django
├── docker-compose.yml        # Orchestration конфигурация
├── requirements.txt          # Python зависимости
├── init-letsencrypt.sh       # Скрипт для получения SSL
├── QUICK_START.md            # Быстрый старт (5 шагов)
└── SSL_SETUP_GUIDE.md        # Полная инструкция по HTTPS
```

## 🚀 Быстрый старт

### Локальная разработка
```bash
# Клонируйте проект
git clone <your-repo-url>
cd django_to_server

# Запустите через Docker
docker-compose up --build

# Откройте браузер
http://localhost:8000
```

### Развертывание на сервере с HTTPS

**1. Подготовка сервера**
```bash
# SSH на сервер
ssh root@your-server-ip

# Установите Docker
curl -fsSL https://get.docker.com -o get-docker.sh && sudo sh get-docker.sh
sudo apt install docker-compose -y

# Откройте порты
sudo ufw allow 80/tcp && sudo ufw allow 443/tcp
```

**2. Настройка DNS**
- Зайдите к регистратору домена
- Создайте A-записи: `@` и `www` → IP вашего сервера
- Подождите 15-30 минут
- 📖 Подробно: `DNS_SETUP_GUIDE.md`

**3. Загрузите проект**
```bash
git clone <your-repo-url>
cd django_to_server
mkdir -p nginx/logs
```

**4. Настройте конфигурацию**
```bash
# Отредактируйте оба файла
nano nginx/nginx.http.conf   # замените yourdomain.com
nano nginx/nginx.https.conf  # замените yourdomain.com
```

**5. Запустите с HTTP**
```bash
docker-compose up --build -d
# Проверьте: http://ваш-домен.com
```

**6. Установите Certbot и получите SSL**
```bash
# Установите Certbot на сервер
sudo apt install certbot -y
sudo mkdir -p /var/www/certbot

# Получите сертификат
sudo certbot certonly --webroot \
    -w /var/www/certbot \
    -d ваш-домен.com \
    -d www.ваш-домен.com \
    --email ваш-email@example.com \
    --agree-tos
```

**7. Включите HTTPS**
```bash
# В docker-compose.yml измените:
# nginx.http.conf → nginx.https.conf

docker-compose up -d --force-recreate nginx
```

**8. Готово!** 🎉 Проверьте: `https://ваш-домен.com`

📖 **Полная инструкция**: `DEPLOY_SIMPLE.md`

## 📚 Документация

- **[QUICK_START.md](QUICK_START.md)** - Краткое руководство (7 шагов)
- **[SSL_SETUP_GUIDE.md](SSL_SETUP_GUIDE.md)** - Полная инструкция с troubleshooting

## 🔧 Полезные команды

```bash
# Логи
docker-compose logs -f

# Перезапуск
docker-compose restart

# Остановка
docker-compose down

# Обновление кода
git pull
docker-compose up --build -d

# Статика
docker-compose exec web python manage.py collectstatic --noinput

# Миграции
docker-compose exec web python manage.py migrate

# Суперпользователь
docker-compose exec web python manage.py createsuperuser

# Проверка SSL сертификата
docker-compose run --rm certbot certificates

# Обновление SSL сертификата
docker-compose run --rm certbot renew
docker-compose exec nginx nginx -s reload
```

## 🛡️ Безопасность для продакшена

Перед запуском на продакшене обязательно:

1. **Измените SECRET_KEY** в `docker-compose.yml`:
```yaml
services:
  web:
    environment:
      - SECRET_KEY=ваш-уникальный-секретный-ключ
```

2. **Отключите DEBUG**:
```yaml
services:
  web:
    environment:
      - DEBUG=False
```

3. **Укажите разрешенные хосты**:
```yaml
services:
  web:
    environment:
      - ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

4. **Используйте сильные пароли** для админ-панели

## 🌐 Требования

- Docker 20.10+
- Docker Compose 1.29+
- Домен с доступом к DNS настройкам
- Сервер с публичным IP (открыты порты 80 и 443)

## 📦 Технологии

- **Backend**: Django 4.2.11
- **WSGI Server**: Gunicorn 21.2.0
- **Web Server**: Nginx (Alpine)
- **SSL**: Let's Encrypt (Certbot)
- **Static Files**: WhiteNoise 6.6.0
- **Images**: Pillow 10.2.0
- **Containerization**: Docker & Docker Compose

## 🐛 Troubleshooting

### Проблема: Статика не загружается
```bash
docker-compose exec web python manage.py collectstatic --noinput
docker-compose restart nginx
```

### Проблема: SSL не работает
```bash
# Проверьте сертификаты
ls -la ./certbot/conf/live/yourdomain.com/

# Проверьте логи
docker-compose logs nginx
docker-compose logs certbot

# Проверьте конфигурацию
docker-compose exec nginx nginx -t
```

### Проблема: DNS не распространился
```bash
# Проверка DNS
nslookup yourdomain.com
dig yourdomain.com

# Онлайн проверка: https://dnschecker.org
```

## 📄 Лицензия

MIT License

## 👨‍💻 Автор

Ваше имя - [@ваш-github](https://github.com/ваш-профиль)

## 🤝 Вклад

Pull requests приветствуются! Для больших изменений сначала откройте issue.

---

**Удачи с вашим проектом! 🚀**

Если возникнут вопросы, см. [SSL_SETUP_GUIDE.md](SSL_SETUP_GUIDE.md) для подробной инструкции.

