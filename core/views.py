from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
import pickle
import numpy as np
import os
from .models import Prediction
from .forms import UserRegisterForm, PredictionForm


def load_model():
    """Load the trained ML model"""
    model_path = os.path.join(os.path.dirname(__file__), '../ml_model/crop_model.pkl')
    try:
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        return model
    except FileNotFoundError:
        return None


def encode_crop_type(crop_type):
    """Encode crop type to numeric value"""
    crop_mapping = {'Wheat': 0, 'Rice': 1, 'Maize': 2}
    return crop_mapping.get(crop_type, 0)


def home(request):
    """Home page view"""
    return render(request, 'home.html')


def register(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! You can now login.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = UserRegisterForm()
    
    return render(request, 'register.html', {'form': form})


def user_login(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('predict')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'login.html')


def user_logout(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required(login_url='login')
def predict(request):
    """Crop yield prediction form view"""
    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            model = load_model()
            if model is None:
                messages.error(request, 'ML model not found. Please contact support.')
                return redirect('predict')
            
            # Extract form data
            rainfall = form.cleaned_data['rainfall']
            area = form.cleaned_data['area']
            soil_n = form.cleaned_data['soil_n']
            soil_p = form.cleaned_data['soil_p']
            soil_k = form.cleaned_data['soil_k']
            soil_ph = form.cleaned_data['soil_ph']
            crop_type = form.cleaned_data['crop_type']
            market_price = form.cleaned_data['market_price']
            total_cost = form.cleaned_data['total_cost']
            
            # Prepare features for prediction
            crop_encoded = encode_crop_type(crop_type)
            features = np.array([[rainfall, area, soil_n, soil_p, soil_k, soil_ph, crop_encoded]])
            
            # Make prediction
            try:
                predicted_yield = float(model.predict(features)[0])
                if predicted_yield < 0:
                    predicted_yield = 0
                
                # Calculate profit/loss
                revenue = predicted_yield * market_price
                profit = revenue - total_cost
                
                # Store prediction in database
                prediction = Prediction.objects.create(
                    user=request.user,
                    rainfall=rainfall,
                    area=area,
                    soil_n=soil_n,
                    soil_p=soil_p,
                    soil_k=soil_k,
                    soil_ph=soil_ph,
                    crop_type=crop_type,
                    predicted_yield=predicted_yield,
                    market_price=market_price,
                    total_cost=total_cost,
                    profit=profit
                )
                
                messages.success(request, 'Prediction saved successfully!')
                return redirect('result', pk=prediction.pk)
            except Exception as e:
                messages.error(request, f'Error during prediction: {str(e)}')
                return redirect('predict')
    else:
        form = PredictionForm()
    
    return render(request, 'predict.html', {'form': form})


@login_required(login_url='login')
def result(request, pk):
    """Display prediction result"""
    prediction = get_object_or_404(Prediction, pk=pk, user=request.user)
    
    is_profitable = prediction.profit > 0
    profit_text = f"₹{prediction.profit:,.2f}" if is_profitable else f"-₹{abs(prediction.profit):,.2f}"
    result_type = "Estimated Profit" if is_profitable else "Estimated Loss"
    
    context = {
        'prediction': prediction,
        'is_profitable': is_profitable,
        'profit_text': profit_text,
        'result_type': result_type,
        'revenue': prediction.predicted_yield * prediction.market_price,
    }
    
    return render(request, 'result.html', context)


@login_required(login_url='login')
def history(request):
    """Display prediction history for logged-in user"""
    predictions = Prediction.objects.filter(user=request.user)
    
    context = {
        'predictions': predictions,
        'total_predictions': predictions.count(),
    }
    
    return render(request, 'history.html', context)


def chatbot(request):
    """Chatbot page view"""
    return render(request, 'chatbot.html')


@require_http_methods(["POST"])
def chatbot_response(request):
    """API endpoint for chatbot responses"""
    message = request.POST.get('message', '').lower().strip()
    
    # Define responses based on keywords
    responses = {
        'fertilizer': {
            'keywords': ['fertilizer', 'nutrient', 'nitrogen', 'phosphorus', 'potassium', 'npk'],
            'response': 'For optimal crop yield, apply balanced NPK fertilizer (20:20:20) at 50kg/ha. Rice needs extra nitrogen, while potatoes need potassium. Apply fertilizer after irrigation for better absorption.'
        },
        'rainfall': {
            'keywords': ['rainfall', 'water', 'irrigation', 'rain', 'drought', 'wet'],
            'response': 'Optimal rainfall for most crops is 600-1200mm annually. During dry seasons, use drip irrigation to save water. Rice needs 1000-1500mm, while wheat needs 450-650mm. Check soil moisture before watering.'
        },
        'soil': {
            'keywords': ['soil', 'ph', 'acidic', 'alkaline', 'soil health', 'soil quality', 'soil test'],
            'response': 'Ideal soil pH is 6.0-7.0 for most crops. Conduct soil testing before planting. Add lime to acidic soils and sulfur to alkaline soils. Maintain soil organic matter at 2-3% through composting.'
        },
        'pest': {
            'keywords': ['pest', 'disease', 'insect', 'bug', 'fungal', 'bacterial'],
            'response': 'Practice crop rotation, use certified seeds, and monitor fields regularly. Apply neem oil for organic pest control. Consult local agricultural extension office for specific pest management in your region.'
        },
        'yield': {
            'keywords': ['yield', 'production', 'improve', 'increase', 'harvest'],
            'response': 'To improve yield: use quality seeds, maintain optimal soil nutrients, ensure proper irrigation, control pests/diseases, and follow crop rotation. Our AI prediction tool can help estimate yield based on your conditions.'
        },
        'weather': {
            'keywords': ['weather', 'temperature', 'season', 'frost', 'heat'],
            'response': 'Check local weather forecasts before planting. Most crops prefer 20-30°C. Protect crops from frost and excessive heat with mulching or shade nets when needed.'
        },
    }
    
    # Find matching response
    for category, data in responses.items():
        if any(keyword in message for keyword in data['keywords']):
            return JsonResponse({'response': data['response']})
    
    # Default response
    return JsonResponse({
        'response': 'I understand your interest in agriculture. For specific farming questions, please contact our helpline: 1800-123-4567. Our experts are available 9 AM - 6 PM, Monday to Friday.'
    })
