#!/bin/bash
# AgroVision 2.0 - Setup & Run Script
# Save this as setup.sh and run: bash setup.sh

echo "🌾 AgroVision 2.0 - Smart Agriculture AI System"
echo "=================================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}Step 1: Checking Python Installation...${NC}"
python3 --version
if [ $? -ne 0 ]; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi
echo -e "${GREEN}✓ Python found${NC}"
echo ""

echo -e "${BLUE}Step 2: Creating Virtual Environment...${NC}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
else
    echo -e "${GREEN}✓ Virtual environment already exists${NC}"
fi
echo ""

echo -e "${BLUE}Step 3: Activating Virtual Environment...${NC}"
source venv/bin/activate
echo -e "${GREEN}✓ Virtual environment activated${NC}"
echo ""

echo -e "${BLUE}Step 4: Installing Dependencies...${NC}"
pip install --upgrade pip
pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Dependencies installed${NC}"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi
echo ""

echo -e "${BLUE}Step 5: Generating ML Model...${NC}"
if [ ! -f "ml_model/crop_model.pkl" ]; then
    python ml_model/create_model.py
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✓ ML model generated${NC}"
    else
        echo "❌ Failed to generate ML model"
        exit 1
    fi
else
    echo -e "${GREEN}✓ ML model already exists${NC}"
fi
echo ""

echo -e "${BLUE}Step 6: Running Database Migrations...${NC}"
python manage.py makemigrations
python manage.py migrate
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Database migrated${NC}"
else
    echo "❌ Failed to migrate database"
    exit 1
fi
echo ""

echo -e "${BLUE}Step 7: Creating Superuser...${NC}"
echo "You'll be prompted to create an admin account."
echo "Enter username, email, and password:"
python manage.py createsuperuser
echo ""

echo -e "${BLUE}Step 8: Collecting Static Files...${NC}"
python manage.py collectstatic --noinput
echo -e "${GREEN}✓ Static files collected${NC}"
echo ""

echo -e "${GREEN}=================================================="
echo "✅ Setup Complete!"
echo "=================================================="
echo ""
echo "🚀 To start the development server, run:"
echo "   source venv/bin/activate"
echo "   python manage.py runserver"
echo ""
echo "📱 Then open your browser to:"
echo "   http://127.0.0.1:8000"
echo ""
echo "🔐 Admin panel at:"
echo "   http://127.0.0.1:8000/admin"
echo ""
echo "📚 Documentation:"
echo "   - README.md - Complete guide"
echo "   - QUICKSTART.md - Quick setup"
echo "   - CODE_DOCUMENTATION.md - Code reference"
echo ""
