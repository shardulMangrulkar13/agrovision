# 📋 Complete Code Documentation

## 🏗️ Architecture Overview

AgroVision 2.0 follows Django's MTV (Model-Template-View) architecture:

```
User Request
    ↓
URL Router (urls.py)
    ↓
View (views.py) → Model (models.py) ← Database
    ↓
Template (HTML) → Response
```

---

## 📊 Database Models

### 1. User Model (Django Built-in)
**Location**: `django.contrib.auth.models.User`

```python
Fields:
- id: AutoField (Primary Key)
- username: CharField(150) - UNIQUE
- email: EmailField
- password: CharField(128) - Hashed
- first_name: CharField(150)
- last_name: CharField(150)
- is_active: BooleanField - Default True
- is_staff: BooleanField - Default False
- is_superuser: BooleanField - Default False
- last_login: DateTimeField
- date_joined: DateTimeField

Methods:
- set_password(password) - Hash password
- check_password(password) - Verify password
- has_perm(perm) - Check permission
```

### 2. Prediction Model
**Location**: `core/models.py`

```python
class Prediction(models.Model):
    CROP_CHOICES = [
        ('Wheat', 'Wheat'),
        ('Rice', 'Rice'),
        ('Maize', 'Maize'),
    ]
    
    # Fields
    user: ForeignKey(User) - Links to user account
    rainfall: FloatField - Annual rainfall in mm
    area: FloatField - Farm area in hectares
    soil_n: FloatField - Nitrogen in kg/ha
    soil_p: FloatField - Phosphorus in kg/ha
    soil_k: FloatField - Potassium in kg/ha
    soil_ph: FloatField - Soil pH (4.0-9.0)
    crop_type: CharField - Choice field (Wheat/Rice/Maize)
    predicted_yield: FloatField - ML predicted yield in tonnes
    market_price: FloatField - Market price in ₹/tonne
    total_cost: FloatField - Total cost in ₹
    profit: FloatField - Calculated profit/loss in ₹
    created_at: DateTimeField - Auto-set to current time
    
    # Metadata
    ordering = ['-created_at'] - Show newest first
    
    # Methods
    __str__() - Returns human-readable string
```

---

## 🔐 Authentication System

### Views

```python
def register(request):
    """Handle user registration"""
    - GET: Display registration form
    - POST: Create new user account
    - Validates: Email unique, password strong
    - Redirects to login on success

def user_login(request):
    """Handle user login"""
    - GET: Display login form
    - POST: Authenticate user
    - Creates session cookie
    - Redirects to predict page

def user_logout(request):
    """Handle user logout"""
    - Clears session
    - Clears cookies
    - Redirects to home
```

### Decorators

```python
@login_required(login_url='login')
def protect_view(request):
    """Decorator to require login"""
    - Redirects to login if not authenticated
    - Applied to: predict, result, history
```

### Forms

```python
class UserRegisterForm(UserCreationForm):
    - Fields: username, email, first_name, last_name, password1, password2
    - Validations: Email unique, passwords match, min 8 chars

class PredictionForm(forms.Form):
    - Fields: rainfall, area, soil_n, soil_p, soil_k, soil_ph, crop_type, market_price, total_cost
    - Validations: Min/max values, required fields
```

---

## 🤖 ML Prediction System

### Model Training

**File**: `ml_model/create_model.py`

```python
Algorithm: RandomForestRegressor
Parameters:
- n_estimators: 50 trees
- max_depth: 15 levels
- random_state: 42 (reproducibility)
- n_jobs: -1 (all cores)

Training Data: 500 synthetic samples
Features: 7 input parameters
Output: Predicted yield (tonnes)
```

### Prediction Flow

```python
def predict(request):
    1. Validate form input
    2. Load ML model from pickle file
    3. Encode crop type (Wheat=0, Rice=1, Maize=2)
    4. Create feature array: [rainfall, area, soil_n, soil_p, soil_k, soil_ph, crop_encoded]
    5. Call model.predict() → get yield
    6. Calculate profit: (yield × price) - cost
    7. Store in database
    8. Display results
```

### Feature Engineering

```
Input Features:
[rainfall, area, soil_n, soil_p, soil_k, soil_ph, crop_type]

Example:
[800, 5, 50, 25, 40, 6.5, 0] → Predicted Yield: 4.2 tonnes
```

---

## 🎯 View Functions

### Home View
```python
def home(request):
    """Display homepage"""
    - Template: home.html
    - Context: None
    - Public: Yes
```

### Prediction View
```python
def predict(request):
    """Crop yield prediction"""
    - Template: predict.html
    - Required Login: Yes
    - GET: Display prediction form
    - POST: 
        1. Validate form
        2. Load ML model
        3. Make prediction
        4. Calculate profit
        5. Save to database
        6. Redirect to result
```

### Result View
```python
def result(request, pk):
    """Display prediction result"""
    - Template: result.html
    - Required Login: Yes
    - Parameters: pk (prediction ID)
    - Access Control: Only view own predictions
    - Context:
        - prediction object
        - is_profitable boolean
        - revenue calculation
        - profit_text formatted
```

### History View
```python
def history(request):
    """Show user's prediction history"""
    - Template: history.html
    - Required Login: Yes
    - Query: All predictions filtered by current user
    - Ordering: Newest first
    - Context:
        - predictions list
        - total_predictions count
```

### Chatbot View
```python
def chatbot(request):
    """Display chatbot interface"""
    - Template: chatbot.html
    - Required Login: No
    - Display: AI chatbot chat window

def chatbot_response(request):
    """API endpoint for chatbot responses"""
    - Method: POST only
    - Returns: JSON response
    - Input: message (POST parameter)
    - Logic: Match keywords → return response
```

---

## 📝 Forms

### UserRegisterForm
```python
Fields:
- username: CharField - Required
- email: EmailField - Required, must be unique
- first_name: CharField - Optional
- last_name: CharField - Optional
- password1: CharField - Required, min 8 chars
- password2: CharField - Required, must match

Validations:
- Email unique check
- Password complexity
- Password confirmation
```

### PredictionForm
```python
Fields:
- rainfall: FloatField - Min 0, example: 800
- area: FloatField - Min 0.1, example: 5
- soil_n: FloatField - Min 0, example: 50
- soil_p: FloatField - Min 0, example: 25
- soil_k: FloatField - Min 0, example: 40
- soil_ph: FloatField - Min 4.0, Max 9.0, example: 6.5
- crop_type: ChoiceField - Required
- market_price: FloatField - Min 100, example: 2000
- total_cost: FloatField - Min 0, example: 50000

Widgets:
- All inputs: form-control class for Bootstrap
- Number inputs: step="0.01" for precision
- Select: dropdown for crop type
```

---

## 🌐 URL Routing

### Project URLs (`agrovision/urls.py`)
```python
/admin/ → Django admin panel
''       → Include core.urls
```

### App URLs (`core/urls.py`)
```python
/                    → home view
/register/           → register view
/login/              → user_login view
/logout/             → user_logout view
/predict/            → predict view
/result/<int:pk>/    → result view
/history/            → history view
/chatbot/            → chatbot view
/api/chatbot-response/ → chatbot_response API
```

---

## 🎨 Templates Structure

### Base Template (base.html)
```html
- Navbar with navigation
- Messages display (alerts)
- Content block
- Footer with helpline
- Bootstrap CDN
- Static files loading
```

### Page Templates
```
home.html      - Hero section, features, how it works
register.html  - Registration form with validation
login.html     - Login form
predict.html   - Input form for prediction
result.html    - Prediction results, profit/loss, recommendations
history.html   - Table of all predictions
chatbot.html   - Chat interface with JavaScript
```

---

## 🔒 Security Considerations

### CSRF Protection
```django
{% csrf_token %} - Added to all forms
Middleware: CsrfViewMiddleware
```

### Password Hashing
```python
Algorithm: PBKDF2
Iterations: 260000
Hash Function: SHA256
Salt: Random
```

### User Privacy
```python
# Users only see their own predictions
predictions = Prediction.objects.filter(user=request.user)

# Users can only view own results
prediction = get_object_or_404(Prediction, pk=pk, user=request.user)
```

### Input Validation
```python
# Form validation prevents invalid data
- Float fields: min/max values
- Choice fields: predefined options
- Required fields: not empty
```

---

## 🛠️ Settings Overview

### Database
```python
ENGINE: sqlite3
NAME: db.sqlite3
```

### Installed Apps
```python
- django.contrib.admin
- django.contrib.auth
- django.contrib.contenttypes
- django.contrib.sessions
- django.contrib.messages
- django.contrib.staticfiles
- core (our app)
```

### Templates
```python
DIRS: ['core/templates']
APP_DIRS: True
Context Processors:
- debug
- request
- auth
- messages
```

### Static Files
```python
STATIC_URL: /static/
STATIC_ROOT: staticfiles/
STATICFILES_DIRS: ['core/static']
```

---

## 📦 Dependencies

### Django (4.2.7)
```
- Web framework
- ORM database access
- Built-in authentication
- Admin panel
- Template engine
```

### scikit-learn (1.3.2)
```
- RandomForestRegressor model
- ML algorithms
- Data preprocessing
```

### NumPy (1.24.3)
```
- Numerical arrays
- Feature transformation
- Array operations
```

### Others
```
- Pillow: Image handling
- requests: HTTP library
- python-decouple: Environment variables
```

---

## 🧪 Testing Examples

### Manual Testing Checklist
- [ ] Register new user
- [ ] Login with credentials
- [ ] Access prediction page
- [ ] Submit prediction form
- [ ] View results
- [ ] Check profit/loss
- [ ] View history
- [ ] Ask chatbot questions
- [ ] Logout
- [ ] Try accessing protected pages (should redirect)

### Sample Prediction Data
```
Rainfall: 800 mm
Area: 5 hectares
Soil N: 50 kg/ha
Soil P: 25 kg/ha
Soil K: 40 kg/ha
Soil pH: 6.5
Crop Type: Wheat
Market Price: 2000 ₹/tonne
Total Cost: 50000 ₹
```

---

## 🚀 Deployment Checklist

- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Update SECRET_KEY
- [ ] Use PostgreSQL database
- [ ] Set up HTTPS/SSL
- [ ] Configure static files serving
- [ ] Set up email backend
- [ ] Use production WSGI server (Gunicorn)
- [ ] Set environment variables
- [ ] Run collectstatic
- [ ] Set up logging
- [ ] Configure cache backend
- [ ] Set secure cookies

---

## 📈 Performance Tips

```python
# Use select_related for foreign keys
predictions = Prediction.objects.select_related('user').all()

# Use only needed fields
predictions = Prediction.objects.only('crop_type', 'predicted_yield')

# Pagination for large results
from django.core.paginator import Paginator
paginator = Paginator(predictions, 10)

# Cache database queries
from django.views.decorators.cache import cache_page
@cache_page(60 * 15)  # Cache for 15 minutes
```

---

This documentation provides complete reference for AgroVision 2.0's codebase!
