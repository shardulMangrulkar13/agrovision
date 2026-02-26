# AgroVision 2.0 - Smart Agriculture AI System

## 🌱 Project Overview

AgroVision 2.0 is a full-stack Django web application that uses machine learning to predict crop yields and help farmers make informed agricultural decisions. The system integrates AI-powered predictions, profit/loss analysis, and an intelligent chatbot for farming advice.

### Key Features
- ✅ User authentication (registration, login, logout)
- ✅ ML-based crop yield prediction
- ✅ Profit/loss calculation
- ✅ Prediction history tracking
- ✅ AI chatbot for farming advice
- ✅ Responsive bootstrap UI
- ✅ SQLite database
- ✅ Admin dashboard

---

## 📁 Project Structure

```
agrovision/
│
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
├── README.md                      # This file
│
├── agrovision/                    # Project settings
│   ├── __init__.py
│   ├── settings.py               # Django configuration
│   ├── urls.py                   # Project URL routing
│   ├── wsgi.py                   # WSGI configuration
│   └── asgi.py                   # ASGI configuration
│
├── core/                          # Main Django app
│   ├── migrations/               # Database migrations
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css         # Custom styling
│   │   └── js/
│   │       └── script.js         # JavaScript utilities
│   ├── templates/                # HTML templates
│   │   ├── base.html             # Base template
│   │   ├── home.html             # Homepage
│   │   ├── register.html         # Registration page
│   │   ├── login.html            # Login page
│   │   ├── predict.html          # Prediction form
│   │   ├── result.html           # Prediction results
│   │   ├── history.html          # Prediction history
│   │   └── chatbot.html          # AI chatbot interface
│   ├── __init__.py
│   ├── admin.py                  # Admin configuration
│   ├── apps.py                   # App configuration
│   ├── models.py                 # Database models
│   ├── views.py                  # View functions
│   ├── forms.py                  # Form definitions
│   ├── urls.py                   # App URL routing
│   └── tests.py                  # Unit tests
│
├── ml_model/                      # Machine learning
│   ├── create_model.py           # ML model training script
│   └── crop_model.pkl            # Trained model (generated)
│
└── db.sqlite3                     # Database (auto-created)
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+ installed
- pip (Python package manager)
- Git (optional)

### Step 1: Clone/Download Project
```bash
cd /Users/shardulmangrulkar/Agro/agrovision
```

### Step 2: Create Virtual Environment
```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Create ML Model
```bash
python ml_model/create_model.py
```
This generates `crop_model.pkl` used for predictions.

### Step 5: Database Setup
```bash
# Create database migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser
# Follow the prompts to create admin credentials
```

### Step 6: Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000**

---

## 📝 Database Models

### User Model (Django Built-in)
```
- id (Primary Key)
- username
- email
- password (hashed)
- first_name
- last_name
- is_active
- date_joined
```

### Prediction Model
```
Fields:
- id (Primary Key)
- user (Foreign Key to User)
- rainfall (Float) - Annual rainfall in mm
- area (Float) - Farm area in hectares
- soil_n (Float) - Nitrogen in kg/ha
- soil_p (Float) - Phosphorus in kg/ha
- soil_k (Float) - Potassium in kg/ha
- soil_ph (Float) - Soil pH value
- crop_type (CharField) - Wheat, Rice, or Maize
- predicted_yield (Float) - AI-predicted yield in tonnes
- market_price (Float) - Market price in ₹/tonne
- total_cost (Float) - Total farming cost in ₹
- profit (Float) - Calculated profit/loss in ₹
- created_at (DateTime) - Timestamp
```

---

## 🔐 Authentication System

### User Registration
- Validation: Email must be unique, password min 8 characters
- Password hashing: Django's PBKDF2 algorithm
- Accessible at: `/register/`

### User Login
- Session-based authentication
- Cookie expiry: 2 weeks
- Accessible at: `/login/`

### Protected Pages
- `/predict/` - Requires login
- `/history/` - Requires login
- `/result/<id>/` - Requires login (only own predictions)

### Logout
- Clears session and cookies
- Accessible at: `/logout/`

---

## 🤖 AI Crop Yield Prediction

### Model Details
- **Algorithm**: Random Forest Regressor
- **Features**: 7 input parameters
- **Training Data**: 500 synthetic agricultural samples
- **Output**: Yield in tonnes

### Prediction Flow
1. User enters farm parameters
2. Crop type is encoded (Wheat=0, Rice=1, Maize=2)
3. Features are formatted as numpy array
4. ML model predicts yield
5. Profit/Loss calculated: `(Yield × Price) - Cost`
6. Result stored in database

### Input Parameters
| Parameter | Type | Range | Example |
|-----------|------|-------|---------|
| Rainfall | Float | 400-1500 mm | 800 |
| Area | Float | 0.1-50 hectares | 5 |
| Soil N | Float | 10-100 kg/ha | 50 |
| Soil P | Float | 5-50 kg/ha | 25 |
| Soil K | Float | 10-80 kg/ha | 40 |
| Soil pH | Float | 5.0-8.5 | 6.5 |
| Crop Type | Choice | Wheat/Rice/Maize | Wheat |

---

## 💰 Profit/Loss Calculation

```
Formula: Profit = (Predicted Yield × Market Price) - Total Cost

Example:
- Predicted Yield: 5 tonnes
- Market Price: ₹2000/tonne
- Revenue: 5 × 2000 = ₹10,000
- Total Cost: ₹7,000
- Profit: ₹10,000 - ₹7,000 = ₹3,000 ✓

Example (Loss):
- Predicted Yield: 2 tonnes
- Market Price: ₹2000/tonne
- Revenue: 2 × 2000 = ₹4,000
- Total Cost: ₹7,000
- Loss: ₹4,000 - ₹7,000 = -₹3,000 ✗
```

---

## 🤖 AI Chatbot System

### Knowledge Base
The chatbot recognizes keywords and provides intelligent responses:

1. **Fertilizer Advice**
   - Keywords: fertilizer, nutrient, nitrogen, phosphorus, potassium, npk
   - Response: NPK recommendations, application tips

2. **Rainfall & Irrigation**
   - Keywords: rainfall, water, irrigation, rain, drought, wet
   - Response: Optimal rainfall ranges, irrigation techniques

3. **Soil Health**
   - Keywords: soil, ph, acidic, alkaline, soil health, soil quality, soil test
   - Response: pH optimization, soil improvement tips

4. **Pest Management**
   - Keywords: pest, disease, insect, bug, fungal, bacterial
   - Response: Organic pest control, crop rotation advice

5. **Yield Improvement**
   - Keywords: yield, production, improve, increase, harvest
   - Response: Farming best practices, optimization tips

6. **Weather**
   - Keywords: weather, temperature, season, frost, heat
   - Response: Temperature management, seasonal tips

### Fallback Response
If question doesn't match any keywords:
```
"Please contact our helpline: 1800-123-4567"
```

---

## 🎨 Frontend Features

### Responsive Design
- Mobile-first approach
- Bootstrap 5 framework
- Works on desktop, tablet, mobile

### Green Agriculture Theme
- Primary color: #28a745 (Green)
- Light background: #f5f7fa
- Cards with hover effects
- Smooth animations

### Navigation Bar
- Home link
- Predict (logged-in users)
- History (logged-in users)
- Chatbot (logged-in users)
- Logout (logged-in users)
- Login/Register (anonymous users)

### Pages Overview
1. **Home** - Welcome page with features and instructions
2. **Register** - User registration form
3. **Login** - User authentication
4. **Predict** - Input form for yield prediction
5. **Result** - Displays prediction and profit/loss
6. **History** - Shows all predictions for user
7. **Chatbot** - AI-powered farming advice
8. **Admin** - Django admin panel (superuser only)

---

## 🛡️ Security Features

### CSRF Protection
- All forms protected with `{% csrf_token %}`
- Middleware: `django.middleware.csrf.CsrfViewMiddleware`

### Password Security
- Minimum 8 characters
- Case sensitivity required
- Common password validation
- Django's PBKDF2 hashing

### User Privacy
- Users only see their own predictions
- Database queries filtered by user
- Session-based access control

### Input Validation
- Form field validation (min/max values)
- Type checking (Float, CharField, Choice)
- Database constraints

---

## 📊 Admin Dashboard

Access at: `/admin/`

### Features
- View all users
- View all predictions
- Filter predictions by crop, date, user
- Search predictions
- Edit/delete predictions
- Manage user accounts

### Superuser Creation
```bash
python manage.py createsuperuser
```

---

## 🧪 Testing & Development

### Creating Test User
1. Register at `/register/`
2. Or via admin panel at `/admin/`

### Making a Prediction
1. Login to your account
2. Go to `/predict/`
3. Fill in farm details
4. Click "Get Prediction"
5. View results and profit/loss

### Testing the Chatbot
- Ask questions about: fertilizer, rainfall, soil, pests, yield, weather
- Try: "What about nitrogen fertilizer?"

### Admin Access
1. Login to `/admin/`
2. View Predictions model
3. Edit or delete predictions

---

## 🐛 Troubleshooting

### Model File Not Found
```
Error: ML model not found
Solution: Run python ml_model/create_model.py
```

### Database Errors
```
Error: no such table: core_prediction
Solution: 
1. python manage.py makemigrations
2. python manage.py migrate
```

### Port Already in Use
```
Error: Address already in use
Solution: python manage.py runserver 8001
```

### Import Errors
```
Error: No module named 'django'
Solution: 
1. Activate virtual environment
2. pip install -r requirements.txt
```

### Static Files Not Loading
```
Solution: python manage.py collectstatic
```

---

## 📞 Support & Contact

**Helpline**: 1800-123-4567
**Hours**: 9 AM - 6 PM, Monday to Friday
**Email**: support@agrovision.com (example)

---

## 🔄 Development Workflow

### Making Code Changes
1. Edit file in code editor
2. Save changes
3. Django auto-reloads (development server)
4. Test in browser

### Adding New Features
1. Update `models.py` (if needed)
2. Create migration: `python manage.py makemigrations`
3. Apply migration: `python manage.py migrate`
4. Update views/forms/templates
5. Test functionality

### Deploying to Production
1. Set `DEBUG = False` in `settings.py`
2. Configure `ALLOWED_HOSTS`
3. Use production database (PostgreSQL recommended)
4. Set up HTTPS/SSL
5. Use Gunicorn/uWSGI server
6. Configure Nginx reverse proxy

---

## 📚 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Django | 4.2.7 | Web framework |
| scikit-learn | 1.3.2 | ML model |
| numpy | 1.24.3 | Numerical computing |
| Pillow | 10.0.0 | Image handling |
| requests | 2.31.0 | HTTP library |

---

## 📄 License

AgroVision 2.0 © 2024. All rights reserved.

---

## 🙏 Acknowledgments

Built with Django, scikit-learn, and Bootstrap
Empowering farmers with AI-powered agriculture solutions

---

## ✨ Future Enhancements

- [ ] Weather API integration
- [ ] Real-time market prices
- [ ] Mobile app
- [ ] Advanced analytics dashboard
- [ ] Crop disease detection (image AI)
- [ ] Multi-language support
- [ ] Email notifications
- [ ] Export reports to PDF

---

**Last Updated**: February 2024
**Version**: 2.0.0
