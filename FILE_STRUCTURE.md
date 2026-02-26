# 📂 Project File Tree - AgroVision 2.0

```
/Users/shardulmangrulkar/Agro/agrovision/
│
├── 📄 manage.py                          # Django management script
├── 📄 requirements.txt                   # Python dependencies
├── 📄 README.md                          # Complete documentation (100+ lines)
├── 📄 QUICKSTART.md                      # Quick setup guide
├── 📄 CODE_DOCUMENTATION.md              # Detailed code reference
├── 📄 FILE_STRUCTURE.md                  # This file
│
├── 📁 agrovision/                        # Django project settings folder
│   ├── 📄 __init__.py                   # Python package marker
│   ├── 📄 settings.py                   # Django configuration (70+ lines)
│   ├── 📄 urls.py                       # Project URL routing
│   ├── 📄 wsgi.py                       # WSGI configuration
│   └── 📄 asgi.py                       # ASGI configuration
│
├── 📁 core/                              # Main Django application
│   ├── 📁 migrations/                   # Database migrations (auto-generated)
│   │   └── 📄 __init__.py
│   │
│   ├── 📁 templates/                    # HTML templates
│   │   ├── 📄 base.html                # Base template (navbar, footer, messages)
│   │   ├── 📄 home.html                # Homepage with features
│   │   ├── 📄 register.html            # User registration form
│   │   ├── 📄 login.html               # User login form
│   │   ├── 📄 predict.html             # Prediction input form
│   │   ├── 📄 result.html              # Prediction results page
│   │   ├── 📄 history.html             # Prediction history table
│   │   └── 📄 chatbot.html             # AI chatbot interface
│   │
│   ├── 📁 static/                       # Static files (CSS, JS, images)
│   │   ├── 📁 css/
│   │   │   └── 📄 style.css            # Main stylesheet (200+ lines)
│   │   │
│   │   └── 📁 js/
│   │       └── 📄 script.js            # JavaScript utilities
│   │
│   ├── 📄 __init__.py                  # Python package marker
│   ├── 📄 admin.py                     # Django admin configuration
│   ├── 📄 apps.py                      # App configuration
│   ├── 📄 models.py                    # Database models (Prediction model)
│   ├── 📄 views.py                     # View functions (150+ lines)
│   ├── 📄 forms.py                     # Form definitions (100+ lines)
│   ├── 📄 urls.py                      # App URL routing
│   └── 📄 tests.py                     # Unit tests (empty, ready for tests)
│
├── 📁 ml_model/                         # Machine Learning models folder
│   ├── 📄 create_model.py              # Model training script (80+ lines)
│   └── 📄 crop_model.pkl               # Trained ML model (generated after running create_model.py)
│
├── 📄 db.sqlite3                        # SQLite database (auto-created after migrate)
│
└── 📁 venv/                             # Virtual environment (created after setup)
    └── [Python packages and libraries]
```

---

## 📊 File Statistics

```
Total Files Created: 20+
Total Lines of Code: 2000+
Total Documentation: 500+ lines

Backend Files:
- Python: 8 files (models, views, forms, urls, etc.)
- HTML: 8 files (templates)
- CSS: 1 file
- JavaScript: 1 file
- Configuration: 5 files (settings, requirements, etc.)

Database:
- Models: 1 (Prediction model)
- Built-in: 1 (User model from Django)
- Tables: 10+ (including Django system tables)
```

---

## 🔄 File Relationships

```
User Request
    ↓
    ├─→ urls.py (route mapping)
    ├─→ views.py (request handling)
    │   ├─→ models.py (database operations)
    │   ├─→ forms.py (validation)
    │   └─→ ml_model/create_model.py (predictions)
    ├─→ templates/*.html (response rendering)
    └─→ static/css/style.css (styling)
           static/js/script.js (interactivity)
```

---

## 📋 File Descriptions

### Core Application Files

| File | Lines | Purpose |
|------|-------|---------|
| `models.py` | 25 | Prediction model schema |
| `views.py` | 160 | Business logic & request handlers |
| `forms.py` | 120 | Input validation forms |
| `urls.py` | 13 | URL routing configuration |
| `admin.py` | 15 | Admin panel setup |
| `apps.py` | 5 | App configuration |

### Django Project Files

| File | Lines | Purpose |
|------|-------|---------|
| `settings.py` | 75 | Project configuration |
| `urls.py` | 10 | Project URL routing |
| `wsgi.py` | 12 | WSGI server config |
| `manage.py` | 15 | Management CLI |

### Frontend Files

| File | Lines | Purpose |
|------|-------|---------|
| `base.html` | 60 | Base template with navbar |
| `home.html` | 60 | Homepage |
| `register.html` | 50 | Registration form |
| `login.html` | 40 | Login form |
| `predict.html` | 100 | Prediction input form |
| `result.html` | 110 | Results display |
| `history.html` | 80 | History table |
| `chatbot.html` | 150 | Chatbot interface |
| `style.css` | 300 | Styling |
| `script.js` | 80 | JavaScript utilities |

### Machine Learning Files

| File | Lines | Purpose |
|------|-------|---------|
| `create_model.py` | 60 | Model training script |
| `crop_model.pkl` | - | Serialized ML model (binary) |

### Documentation Files

| File | Lines | Purpose |
|------|-------|---------|
| `README.md` | 350 | Complete documentation |
| `QUICKSTART.md` | 150 | Quick setup guide |
| `CODE_DOCUMENTATION.md` | 450 | Detailed code reference |

---

## 🎯 How Files Work Together

### 1. User Registration Flow
```
register.html → forms.py (UserRegisterForm) → views.py (register) 
→ models.py (User) → database
```

### 2. Prediction Flow
```
predict.html → forms.py (PredictionForm) → views.py (predict)
→ ml_model/crop_model.pkl (prediction)
→ models.py (Prediction model) → database
→ result.html (display)
```

### 3. Chatbot Flow
```
chatbot.html → script.js (AJAX POST)
→ views.py (chatbot_response)
→ Knowledge base logic (keywords matching)
→ JSON response
```

### 4. Admin Panel Flow
```
/admin/ → admin.py (PredictionAdmin)
→ models.py (Prediction model)
→ database (CRUD operations)
```

---

## 📁 Directory Structure Explanation

### `/agrovision/` - Project Configuration
Contains Django project settings and main URL routing.
All apps include their URLs here.

### `/core/` - Main Application
Contains all business logic, models, views, and templates.
This is where most development happens.

### `/core/templates/` - HTML Files
Django looks for templates here first (APP_DIRS=True in settings).
Each page gets its own template file.

### `/core/static/` - Static Assets
CSS and JavaScript files served directly by Django.
In production, would be served by Nginx/Apache.

### `/ml_model/` - Machine Learning
Contains the trained model and training script.
Model is loaded when making predictions.

---

## ⚙️ How to Add New Features

### Adding a New Page
1. Create HTML in `core/templates/newpage.html`
2. Create view function in `core/views.py`
3. Add URL route in `core/urls.py`
4. Link from navigation in `base.html`

### Adding a New Database Field
1. Add field in `core/models.py`
2. Run `python manage.py makemigrations`
3. Run `python manage.py migrate`
4. Update `core/forms.py` if needed
5. Update template if needed

### Adding Admin Functionality
1. Update `core/admin.py`
2. Add ModelAdmin class with custom options
3. Access at `/admin/`

---

## 🚀 Deployment File Changes

### For Production
1. Update `settings.py`:
   - Set `DEBUG = False`
   - Update `SECRET_KEY`
   - Configure `ALLOWED_HOSTS`
   - Switch to PostgreSQL

2. Create `.env` file (not tracked in git):
   ```
   SECRET_KEY=your-secret-key
   DEBUG=False
   DB_NAME=agrovision
   ```

3. Create `requirements-prod.txt`:
   ```
   gunicorn
   psycopg2-binary
   whitenoise
   django-environ
   ```

---

## 📊 Database Schema Files

Django auto-generates SQL from models:

```sql
-- Generated from models.py
CREATE TABLE core_prediction (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    rainfall REAL NOT NULL,
    area REAL NOT NULL,
    soil_n REAL NOT NULL,
    soil_p REAL NOT NULL,
    soil_k REAL NOT NULL,
    soil_ph REAL NOT NULL,
    crop_type VARCHAR(20) NOT NULL,
    predicted_yield REAL NOT NULL,
    market_price REAL NOT NULL,
    total_cost REAL NOT NULL,
    profit REAL NOT NULL,
    created_at DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES auth_user(id)
);
```

---

## 🔍 File Access Patterns

```
Public Pages (no login required):
- home.html
- register.html
- login.html
- chatbot.html

Protected Pages (login required):
- predict.html
- result.html
- history.html

Admin Only:
- /admin/ (requires superuser)
```

---

## 💾 Storage Locations

```
Database: db.sqlite3
Models: ml_model/crop_model.pkl
Media: media/ (configured in settings)
Static: static/ (collected by collectstatic)
Logs: Can be configured in settings
```

---

## 🔐 Sensitive Files (Don't Commit)

```
db.sqlite3         # Database with user data
.env              # Environment variables
venv/             # Virtual environment
*.pyc             # Compiled Python
__pycache__/      # Python cache
*.pkl.backup      # Model backups
```

---

## ✅ Checklist After Setup

- [ ] All files created ✓
- [ ] Dependencies installed ✓
- [ ] Database migrated ✓
- [ ] Superuser created ✓
- [ ] ML model generated ✓
- [ ] Server running ✓
- [ ] Homepage accessible ✓
- [ ] Admin panel accessible ✓

---

**Complete AgroVision 2.0 File Structure Ready! 🚀**
