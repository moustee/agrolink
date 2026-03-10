# 🌾 AgroLink

> A marketplace platform connecting smallholder farmers directly to buyers — cutting out middlemen and improving farmer earnings.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square)
![Django](https://img.shields.io/badge/Django-5.0-green?style=flat-square)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?style=flat-square)
![Africa's Talking](https://img.shields.io/badge/Africa's%20Talking-SMS-red?style=flat-square)

## Overview

AgroLink removes the middlemen between farmers and food buyers. Farmers list their produce with quantities and prices; buyers browse, place orders, and get connected directly. SMS notifications (via Africa's Talking) keep both parties updated through every step.

## Features

- 👨‍🌾 **Farmer Profiles** — Verified farmer accounts with location, farm size, and produce listing
- 🛒 **Marketplace** — Browse, search, and filter produce by type, location, and price
- 📦 **Order Management** — Full order lifecycle: placed → confirmed → shipped → delivered
- 📱 **SMS Notifications** — Automated SMS alerts via Africa's Talking API at every order stage
- ⭐ **Ratings & Reviews** — Buyers can rate farmers after delivery, building trust
- 🔍 **Smart Search** — Filter by crop type, region, availability, price range
- 📊 **Farmer Dashboard** — Track listings, orders, earnings, and ratings

## Tech Stack

| Layer | Tech |
|---|---|
| Backend | Python, Django 5 |
| Database | MySQL |
| Frontend | HTML, CSS, JavaScript, Bootstrap 5 |
| SMS | Africa's Talking API |
| Images | Pillow (product photos) |

## Setup

```bash
git clone https://github.com/moustee/agrolink.git
cd agrolink
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your credentials
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Environment Variables

```env
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=agrolink_db
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306

# Africa's Talking
AT_USERNAME=sandbox
AT_API_KEY=your-at-api-key
```

## SMS Notifications

AgroLink uses Africa's Talking for SMS. To test locally, use the **sandbox** environment.
1. Sign up at [africastalking.com](https://africastalking.com)
2. Get your sandbox API key
3. Set `AT_USERNAME=sandbox` and `AT_API_KEY=your-key` in `.env`

## Project Structure

```
agrolink/
├── agrolink/           # Project settings
├── accounts/           # Farmer & buyer profiles, auth
├── marketplace/        # Product listings, search
├── orders/             # Order management
├── notifications/      # SMS via Africa's Talking
├── templates/          # HTML templates
├── static/             # CSS, JS, images
└── manage.py
```

## Author

**Mustapha Bello Muhammad** — [@moustee](https://github.com/moustee)

## License

MIT
