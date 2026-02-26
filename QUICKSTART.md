# 🚀 AgroVision 2.0 - Quick Start Guide

## ⚡ 5-Minute Setup

### 1️⃣ Install Python & Navigate
```bash
# Make sure you're in the project directory
cd /Users/shardulmangrulkar/Agro/agrovision
```

### 2️⃣ Create Virtual Environment
```bash
# Create venv
python3 -m venv venv

# Activate it
source venv/bin/activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Generate ML Model
```bash
python ml_model/create_model.py
```
✅ Creates `ml_model/crop_model.pkl`

### 5️⃣ Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 6️⃣ Start Server
```bash
python manage.py runserver
```

### 7️⃣ Access Application
- **Main App**: http://127.0.0.1:8000
- **Admin Panel**: http://127.0.0.1:8000/admin

---

## 📋 What You Get

✅ User Registration & Login
✅ ML-Powered Crop Yield Prediction
✅ Profit/Loss Calculation
✅ Prediction History
✅ AI Chatbot
✅ Admin Dashboard
✅ Responsive Design

---

## 🧑‍💻 Testing the App

### 1. Create Account
- Go to http://127.0.0.1:8000/register/
- Enter details and register

### 2. Make a Prediction
- Login to your account
- Click "Predict" → Fill form → Submit
- View results with profit/loss

### 3. Try Chatbot
- Ask about farming topics
- Examples: "fertilizer", "rainfall", "soil pH"

### 4. Admin Panel
- Login at http://127.0.0.1:8000/admin/
- View all predictions
- Manage users

---

## 📂 Key Files

| File | Purpose |
|------|---------|
| `settings.py` | Django configuration |
| `models.py` | Database models |
| `views.py` | Business logic |
| `forms.py` | Form validation |
| `urls.py` | URL routing |
| `templates/` | HTML pages |
| `static/css/style.css` | Styling |

---

## 🆘 Common Issues & Fixes

| Issue | Fix |
|-------|-----|
| `ModuleNotFoundError: No module named 'django'` | Run: `pip install -r requirements.txt` |
| `Model not found error` | Run: `python ml_model/create_model.py` |
| `No such table: core_prediction` | Run: `python manage.py migrate` |
| `Port 8000 in use` | Run: `python manage.py runserver 8001` |

---

## 📊 Database Schema

```sql
-- Users Table (Django built-in)
CREATE TABLE auth_user (
    id INTEGER PRIMARY KEY,
    username VARCHAR(150) UNIQUE,
    email VARCHAR(254),
    password VARCHAR(128),
    first_name VARCHAR(150),
    last_name VARCHAR(150)
);

-- Predictions Table
CREATE TABLE core_prediction (
    id INTEGER PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    rainfall FLOAT,
    area FLOAT,
    soil_n FLOAT,
    soil_p FLOAT,
    soil_k FLOAT,
    soil_ph FLOAT,
    crop_type VARCHAR(20),
    predicted_yield FLOAT,
    market_price FLOAT,
    total_cost FLOAT,
    profit FLOAT,
    created_at DATETIME
);
```

---

## 🔌 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Home page |
| `/register/` | POST | Register user |
| `/login/` | POST | Login |
| `/logout/` | GET | Logout |
| `/predict/` | GET, POST | Prediction form |
| `/result/<id>/` | GET | View result |
| `/history/` | GET | Prediction history |
| `/chatbot/` | GET | Chatbot interface |
| `/api/chatbot-response/` | POST | Chatbot API |
| `/admin/` | GET | Admin panel |

---

## 🎯 Project Structure at a Glance

```
agrovision/
├── manage.py                 # Django CLI
├── requirements.txt          # Dependencies
├── README.md                 # Full documentation
├── QUICKSTART.md             # This file
├── db.sqlite3                # Database (auto-created)
├── agrovision/               # Project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── core/                     # Main app
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── templates/            # HTML files
│   └── static/               # CSS, JS
├── ml_model/
│   ├── create_model.py
│   └── crop_model.pkl        # Generated model
└── venv/                     # Virtual environment
```

---

## 💡 Tips & Tricks

### Run in Background
```bash
nohup python manage.py runserver &
```

### Access from Network
```bash
python manage.py runserver 0.0.0.0:8000
```

### Create Another Superuser
```bash
python manage.py createsuperuser
```

### Reset Database
```bash
rm db.sqlite3
python manage.py migrate
```

### View Django Shell
```bash
python manage.py shell
```

### Test ML Model
```python
import pickle
import numpy as np
model = pickle.load(open('ml_model/crop_model.pkl', 'rb'))
# rainfall, area, soil_n, soil_p, soil_k, soil_ph, crop_type
features = np.array([[800, 5, 50, 25, 40, 6.5, 0]])
print(model.predict(features))
```

---

## 🌟 Next Steps

1. ✅ Complete setup
2. 🧪 Test all features
3. 👤 Create test accounts
4. 📊 Make predictions
5. 💬 Try chatbot
6. 📈 Review predictions in admin

---

## 📞 Support

- Check `README.md` for detailed docs
- Helpline: 1800-123-4567
- Hours: 9 AM - 6 PM, Mon-Fri

---

**Happy Farming with AgroVision 2.0! 🌾**
