# 🏗️ AgroVision 2.0 - System Architecture & Data Flow

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                              │
│                      (Web Browser)                                │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │  HTML5 Templates, Bootstrap CSS, JavaScript               │  │
│  │  - Responsive Design                                       │  │
│  │  - Real-time Chat (AJAX)                                   │  │
│  │  - Form Validation                                         │  │
│  └────────────────────────────────────────────────────────────┘  │
└────────────────┬──────────────────────────────┬───────────────────┘
                 │ HTTP Requests                │ AJAX Requests
                 ▼                              ▼
        ┌────────────────────┐         ┌─────────────────────┐
        │  Django URL Router  │         │ Chatbot API Endpoint│
        │ (urls.py)           │         │ (/api/chatbot-*)    │
        └────────┬───────────┘         └──────────┬──────────┘
                 │                               │
                 ▼                               ▼
      ┌──────────────────────────┐    ┌────────────────────────┐
      │   VIEW LAYER (views.py)   │    │  View: chatbot_response│
      │  ┌─────────────────────┐ │    │  - Match keywords     │
      │  │ home()              │ │    │  - Return response    │
      │  │ register()          │ │    │ (JSON)                │
      │  │ user_login()        │ │    └────────────────────────┘
      │  │ user_logout()       │ │
      │  │ predict()           │ │
      │  │ result()            │ │
      │  │ history()           │ │
      │  │ chatbot()           │ │
      │  └─────────────────────┘ │
      └──────┬─────────────────────┘
             │
    ┌────────┴─────────────────────────────────┐
    │                                           │
    ▼                                           ▼
┌─────────────────────────────┐    ┌──────────────────────────┐
│   MODEL LAYER (models.py)    │    │  FORM LAYER (forms.py)   │
│  ┌───────────────────────┐   │    │  ┌────────────────────┐   │
│  │ User Model            │   │    │  │ UserRegisterForm   │   │
│  │  - id, username       │   │    │  │  - Validate email  │   │
│  │  - email, password    │   │    │  │  - Check password  │   │
│  │  - first_name, etc    │   │    │  │                    │   │
│  └───────────────────────┘   │    │  └────────────────────┘   │
│  ┌───────────────────────┐   │    │  ┌────────────────────┐   │
│  │ Prediction Model      │   │    │  │ PredictionForm     │   │
│  │  - user (FK)          │   │    │  │  - Validate inputs │   │
│  │  - rainfall, area     │   │    │  │  - Min/max values  │   │
│  │  - soil_n, p, k, ph   │   │    │  │  - Choice field    │   │
│  │  - crop_type          │   │    │  │                    │   │
│  │  - predicted_yield    │   │    │  │                    │   │
│  │  - profit/loss        │   │    │  │                    │   │
│  │  - created_at         │   │    │  │                    │   │
│  └───────────────────────┘   │    │  └────────────────────┘   │
└──────────┬────────────────────┘    └──────────────────────────┘
           │
           ▼
    ┌─────────────────────┐
    │   DATABASE LAYER    │
    │  (SQLite3)          │
    │  ┌────────────────┐ │
    │  │ auth_user      │ │
    │  │ core_prediction│ │
    │  │ Sessions       │ │
    │  │ Migrations     │ │
    │  └────────────────┘ │
    └─────────────────────┘
```

---

## Data Flow Diagrams

### 1. User Registration Flow

```
User Input (HTML Form)
       │
       ▼
┌──────────────────────┐
│  register (view)     │
│  - Check POST method │
└──────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│  UserRegisterForm validation │
│  - Email unique?             │
│  - Password strong?          │
│  - Passwords match?          │
└──────────────────────────────┘
       │
       ▼ (Valid)
┌──────────────────────┐
│  form.save()         │
│  Hash password       │
│  Create User object  │
└──────────────────────┘
       │
       ▼
┌──────────────────────┐
│  Save to Database    │
│  auth_user table     │
└──────────────────────┘
       │
       ▼
┌──────────────────────┐
│  Show Success        │
│  Redirect to login   │
└──────────────────────┘
```

### 2. Crop Prediction Flow

```
User Input Form
│ - Rainfall
│ - Area
│ - Soil properties
│ - Crop type
│ - Market price
│ - Total cost
└────────────┐
             ▼
    ┌─────────────────────┐
    │  predict (view)     │
    │  - Validate form    │
    └─────────────────────┘
             │
             ▼
    ┌──────────────────────────┐
    │  Load ML Model           │
    │  (crop_model.pkl)        │
    └──────────────────────────┘
             │
             ▼
    ┌──────────────────────────┐
    │  Encode Crop Type        │
    │  Wheat=0, Rice=1, Maize=2│
    └──────────────────────────┘
             │
             ▼
    ┌──────────────────────────┐
    │  Create Feature Array    │
    │  [rainfall, area, ...]   │
    └──────────────────────────┘
             │
             ▼
    ┌──────────────────────────┐
    │  ML Model Prediction     │
    │  RandomForestRegressor   │
    │  predict(features)       │
    │  Returns: yield (tonnes) │
    └──────────────────────────┘
             │
             ▼
    ┌──────────────────────────┐
    │  Calculate Profit/Loss   │
    │  revenue = yield × price │
    │  profit = revenue - cost │
    └──────────────────────────┘
             │
             ▼
    ┌──────────────────────────┐
    │  Create Prediction       │
    │  Object & Save           │
    │  to core_prediction      │
    └──────────────────────────┘
             │
             ▼
    ┌──────────────────────────┐
    │  Display Result Page     │
    │  - Yield: X tonnes       │
    │  - Profit/Loss: ₹Y       │
    │  - Recommendations       │
    └──────────────────────────┘
```

### 3. Chatbot Interaction Flow

```
User Types Question
│ "Tell me about fertilizer"
└──────────────┐
               ▼
    ┌──────────────────────────┐
    │  chatbot_response (view) │
    │  - Receive message (POST)│
    └──────────────────────────┘
               │
               ▼
    ┌──────────────────────────┐
    │  Convert to lowercase    │
    │  "tell me about..."      │
    └──────────────────────────┘
               │
               ▼
    ┌──────────────────────────┐
    │  Match Keywords          │
    │  Loop through responses  │
    │  Check if keyword in msg │
    └──────────────────────────┘
               │
        ┌──────┴──────┬──────────┬────────┬────────┬──────────┐
        │             │          │        │        │          │
        ▼ (Match)     ▼ (Match)  ▼        ▼        ▼          ▼
    Fertilizer   Rainfall    Soil    Pest   Yield  Weather
        │             │          │        │        │
        └──────────────┼──────────┼────────┼────────┘
                       │
                       ▼
        ┌─────────────────────────────┐
        │  Found matching response    │
        │  Prepare JSON response      │
        │  {'response': '...'}        │
        └─────────────────────────────┘
                       │
        ┌──────────────┴──────────────┐
        │ (No match)                  │ (Match)
        ▼                             ▼
    ┌──────────────────┐      ┌───────────────────┐
    │ Return Helpline  │      │ Return Suggestion │
    │ "Call 1800..."   │      │ "For optimal..."  │
    └──────────────────┘      └───────────────────┘
        │                          │
        └───────────┬──────────────┘
                    ▼
        ┌──────────────────────┐
        │ Send JSON to Browser │
        │ (AJAX Response)      │
        └──────────────────────┘
                    │
                    ▼
        ┌──────────────────────────┐
        │ Display in Chat Window   │
        │ Scroll to bottom         │
        │ User can see response    │
        └──────────────────────────┘
```

### 4. Authentication Flow

```
┌──────────────────────┐
│  User (Not Logged In)│
└──────────────────────┘
         │
         ▼
    Tries to access /predict/
         │
         ▼
    ┌──────────────────────────────┐
    │  @login_required decorator   │
    │  Checks: request.user        │
    │  .is_authenticated?          │
    └──────────────────────────────┘
         │
    ┌────┴────┐
    │ (No)    │ (Yes)
    ▼         ▼
Redirect   Grant
to /login/ Access
    │
    ▼
┌──────────────────┐
│ Display login.html
└──────────────────┘
    │
    ▼
User enters credentials
    │
    ▼
authenticate(username, password)
    │
    ├─→ Find user in auth_user
    │
    ├─→ Check password hash
    │
    ├─→ Match found?
    │
    ├─→ create session
    │
    └─→ set cookie (2 weeks)
    │
    ▼
Redirect to /predict/
    │
    ▼
User now has access
```

---

## Database Relationships

```
┌─────────────────────────────┐
│       auth_user             │
├─────────────────────────────┤
│ id (PK)                     │
│ username (UNIQUE)           │
│ email                       │
│ password (hashed)           │
│ first_name                  │
│ last_name                   │
│ is_active                   │
│ date_joined                 │
└──────────────┬──────────────┘
               │
               │ One User → Many Predictions
               │
               ▼
┌─────────────────────────────┐
│   core_prediction           │
├─────────────────────────────┤
│ id (PK)                     │
│ user_id (FK) ←──────────────┤
│ rainfall                    │
│ area                        │
│ soil_n, soil_p, soil_k      │
│ soil_ph                     │
│ crop_type                   │
│ predicted_yield             │
│ market_price                │
│ total_cost                  │
│ profit                      │
│ created_at                  │
└─────────────────────────────┘
```

---

## ML Model Processing

```
Raw Input Data
┌─────────────────────────────────────────┐
│ rainfall: 800                           │
│ area: 5                                 │
│ soil_n: 50                              │
│ soil_p: 25                              │
│ soil_k: 40                              │
│ soil_ph: 6.5                            │
│ crop_type: "Wheat"                      │
└─────────────────────────────────────────┘
    │
    ▼
Data Preprocessing
┌─────────────────────────────────────────┐
│ Encode crop_type: Wheat → 0            │
│ Create array: [800, 5, 50, 25, 40,     │
│               6.5, 0]                   │
└─────────────────────────────────────────┘
    │
    ▼
Feed to ML Model
┌──────────────────────────────┐
│ RandomForestRegressor        │
│ - 50 decision trees          │
│ - Max depth: 15              │
│ - Predicts based on patterns │
│ from training data           │
└──────────────────────────────┘
    │
    ▼
Prediction Output
┌──────────────────────────────┐
│ predicted_yield = 4.2 tonnes │
└──────────────────────────────┘
    │
    ▼
Post-Processing
┌──────────────────────────────┐
│ Calculate:                   │
│ revenue = 4.2 × 2000 = 8400 │
│ profit = 8400 - 7000 = 1400 │
└──────────────────────────────┘
    │
    ▼
Result to User
┌──────────────────────────────┐
│ Display with formatting:     │
│ "Estimated Profit: ₹1,400"   │
└──────────────────────────────┘
```

---

## Application State Management

```
SESSION MANAGEMENT
├─ User Login → Create Session
├─ Store in Browser Cookie
├─ Cookie Expiry: 2 weeks
├─ Checked on each request
└─ Logout → Clear Session

REQUEST LIFECYCLE
├─ User Request
├─ Middleware Processing
├─ URL Resolution
├─ View Execution
├─ Template Rendering
├─ Response Generation
└─ Browser Display

AUTHENTICATION CHECKS
├─ @login_required decorator
├─ request.user.is_authenticated
├─ User-object filtering
├─ Permission checking
└─ Access Control
```

---

## Security Flow

```
┌──────────────────┐
│  User Input      │
└────────┬─────────┘
         │
         ▼
┌────────────────────────────────┐
│ CSRF Protection                │
│ - Token in form                │
│ - Middleware validation        │
└────────────────────────────────┘
         │
         ▼
┌────────────────────────────────┐
│ Input Validation               │
│ - Type checking                │
│ - Min/max values               │
│ - Required fields              │
│ - Choice field validation      │
└────────────────────────────────┘
         │
         ▼
┌────────────────────────────────┐
│ SQL Injection Prevention        │
│ - Django ORM                   │
│ - Parameterized queries        │
└────────────────────────────────┘
         │
         ▼
┌────────────────────────────────┐
│ Authentication Check           │
│ - Session validation           │
│ - User verification            │
└────────────────────────────────┘
         │
         ▼
┌────────────────────────────────┐
│ Process Safe Data              │
└────────────────────────────────┘
```

---

## Deployment Architecture

```
┌──────────────────────────────────────────────────┐
│  Production Environment                          │
├──────────────────────────────────────────────────┤
│  ┌────────────────────────────────────────────┐  │
│  │  Nginx (Reverse Proxy)                     │  │
│  │  - Static file serving                     │  │
│  │  - Load balancing                          │  │
│  └────────────────────────────────────────────┘  │
│         │                                        │
│         ▼                                        │
│  ┌────────────────────────────────────────────┐  │
│  │  Gunicorn (Application Server)             │  │
│  │  - Multiple worker processes               │  │
│  │  - Django application                      │  │
│  └────────────────────────────────────────────┘  │
│         │                                        │
│         ▼                                        │
│  ┌────────────────────────────────────────────┐  │
│  │  PostgreSQL Database                       │  │
│  │  - Production data                         │  │
│  │  - Backup strategy                         │  │
│  └────────────────────────────────────────────┘  │
│                                                  │
│  ┌────────────────────────────────────────────┐  │
│  │  Static Files (Collectstatic)              │  │
│  │  - CSS, JS, Images                         │  │
│  │  - Served by Nginx                         │  │
│  └────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────┘
```

---

## Component Interaction Matrix

```
Component       Uses            Called By
─────────────────────────────────────────
views.py        models.py       urls.py
                forms.py
                templates/
                ml_model/

models.py       Django ORM      views.py
                                admin.py

forms.py        models.py       views.py
                Django forms

templates/      static/         views.py
                Django template

static/         JavaScript      templates/
                CSS

ml_model/       scikit-learn    views.py
                numpy

admin.py        models.py       Django admin

urls.py         views.py        Django router
```

---

This architecture ensures:
✅ Clean separation of concerns
✅ Easy testing
✅ Scalability
✅ Security
✅ Maintainability
✅ Performance
