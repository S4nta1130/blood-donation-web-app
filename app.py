from flask import Flask, render_template, request, jsonify, redirect, url_for
from pymongo import MongoClient
from datetime import datetime
import requests
from bs4 import BeautifulSoup
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# MongoDB Connection
client = None
db = None
donors_collection = None
contacts_collection = None
mongo_connected = False

mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
mongo_db_name = os.getenv('MONGO_DB_NAME', 'blood_donation')

try:
    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
    client.server_info()  # Force connection check
    db = client[mongo_db_name]
    donors_collection = db['donors']
    contacts_collection = db['contacts']
    mongo_connected = True
    print(f"✓ Connected to MongoDB successfully at {mongo_uri}")
except Exception as e:
    print(f"✗ MongoDB Connection Error: {e}")

# Blood Stock Data Cache
blood_stock_cache = None
cache_timestamp = None

def fetch_blood_stock():
    """Fetch blood stock data from government API"""
    global blood_stock_cache, cache_timestamp
    try:
        # Try to fetch from Raktkosh API
        url = "https://raktkosh.nabhindiahs.info/api/bloodsearch/availability"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            blood_stock_cache = response.json()
            cache_timestamp = datetime.now()
            return blood_stock_cache
    except:
        pass
    
    # Fallback: Return mock data
    return get_mock_blood_stock()

def get_mock_blood_stock():
    """Return mock blood stock data for demo"""
    return {
        "states": [
            {
                "state": "Tamil Nadu",
                "blood_groups": {
                    "O+": 450,
                    "O-": 180,
                    "A+": 320,
                    "A-": 140,
                    "B+": 280,
                    "B-": 120,
                    "AB+": 95,
                    "AB-": 45
                }
            },
            {
                "state": "Karnataka",
                "blood_groups": {
                    "O+": 380,
                    "O-": 160,
                    "A+": 290,
                    "A-": 130,
                    "B+": 250,
                    "B-": 110,
                    "AB+": 85,
                    "AB-": 40
                }
            },
            {
                "state": "Andhra Pradesh",
                "blood_groups": {
                    "O+": 420,
                    "O-": 170,
                    "A+": 310,
                    "A-": 135,
                    "B+": 270,
                    "B-": 115,
                    "AB+": 90,
                    "AB-": 42
                }
            }
        ]
    }

@app.route('/')
def home():
    """Home page"""
    blood_stock = fetch_blood_stock()
    tamil_nadu_stock = blood_stock['states'][0] if blood_stock.get('states') else None
    return render_template('home.html', tamil_nadu_stock=tamil_nadu_stock)

@app.route('/about')
def about():
    """About Us page"""
    return render_template('about.html')

@app.route('/blood-facts')
def blood_facts():
    """Blood Facts page"""
    return render_template('blood_facts.html')

@app.route('/blood-on-call')
def blood_on_call():
    """Blood On Call page"""
    return render_template('blood_on_call.html')

@app.route('/blood-donors')
def blood_donors():
    """Blood Donors Listing page"""
    if donors_collection is None:
        return render_template('donors.html', donors=[], total_donors=0, error="Database is unavailable. Please try again later.")

    try:
        donors = list(donors_collection.find({}, {'_id': 0}))
        blood_group = request.args.get('blood_group', None)
        
        if blood_group:
            donors = [d for d in donors if d.get('blood_group') == blood_group]
        
        return render_template('donors.html', donors=donors, total_donors=len(donors))
    except Exception as e:
        return render_template('donors.html', donors=[], total_donors=0, error=str(e))

@app.route('/donor/<donor_email>')
def donor_detail(donor_email):
    """Individual donor detail page"""
    if donors_collection is None:
        return render_template('404.html'), 404

    try:
        donor = donors_collection.find_one({'email': donor_email}, {'_id': 0})
        if donor:
            return render_template('donor_detail.html', donor=donor)
        else:
            return render_template('404.html'), 404
    except Exception as e:
        return render_template('404.html'), 404

@app.route('/services')
def services():
    """Services page"""
    return render_template('services.html')

@app.route('/gallery')
def gallery():
    """Gallery page"""
    return render_template('gallery.html')

@app.route('/videos')
def videos():
    """Videos page"""
    return render_template('videos.html')

@app.route('/faq')
def faq():
    """FAQ page"""
    return render_template('faq.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page with form handling"""
    if request.method == 'POST':
        try:
            if contacts_collection is None:
                return render_template('contact.html', error="Database is unavailable. Please try again later.")

            data = {
                'name': request.form.get('name', '').strip(),
                'email': request.form.get('email', '').strip(),
                'phone': request.form.get('phone', '').strip(),
                'subject': request.form.get('subject', '').strip(),
                'message': request.form.get('message', '').strip(),
                'timestamp': datetime.now()
            }
            
            if not all([data['name'], data['email'], data['message']]):
                return render_template('contact.html', error="Please fill all required fields")
            
            contacts_collection.insert_one(data)
            return render_template('contact.html', success="Thank you! We'll contact you soon.")
        except Exception as e:
            return render_template('contact.html', error=f"Error: {str(e)}")
    
    return render_template('contact.html')

@app.route('/register-donor', methods=['GET', 'POST'])
def register_donor():
    """Donor registration form"""
    if request.method == 'POST':
        try:
            if donors_collection is None:
                error_msg = 'Database is unavailable. Please try again later.'
                return render_template('register_donor.html', error=error_msg), 500

            data = {
                'name': request.form.get('name', '').strip(),
                'age': int(request.form.get('age', 0)),
                'blood_group': request.form.get('blood_group', '').strip(),
                'phone': request.form.get('phone', '').strip(),
                'email': request.form.get('email', '').strip(),
                'city': request.form.get('city', '').strip(),
                'last_donation_date': request.form.get('last_donation_date', ''),
                'timestamp': datetime.now()
            }
            
            # Validation
            if not all([data['name'], data['age'], data['blood_group'], data['phone'], data['email']]):
                error_msg = 'Please fill all required fields'
                return render_template('register_donor.html', error=error_msg), 400
            
            if data['age'] < 18 or data['age'] > 65:
                error_msg = 'Age must be between 18 and 65'
                return render_template('register_donor.html', error=error_msg), 400
            
            if len(data['phone']) != 10 or not data['phone'].isdigit():
                error_msg = 'Invalid phone number'
                return render_template('register_donor.html', error=error_msg), 400
            
            # Check for duplicate email
            if donors_collection.find_one({'email': data['email']}):
                error_msg = 'Email already registered'
                return render_template('register_donor.html', error=error_msg), 400
            
            donors_collection.insert_one(data)
            return redirect(url_for('thank_you'))
        
        except ValueError as e:
            error_msg = 'Invalid input data'
            return render_template('register_donor.html', error=error_msg), 400
        except Exception as e:
            error_msg = f'Error: {str(e)}'
            return render_template('register_donor.html', error=error_msg), 400
    
    return render_template('register_donor.html')

@app.route('/registration-success')
def thank_you():
    """Thank you page after donor registration"""
    return render_template('thank_you.html')

@app.route('/blood-availability')
def blood_availability():
    """Live Blood Stock page"""
    blood_stock = fetch_blood_stock()
    return render_template('blood_availability.html', blood_stock=blood_stock)

@app.route('/api/blood-stock')
def api_blood_stock():
    """API endpoint for blood stock"""
    blood_stock = fetch_blood_stock()
    return jsonify(blood_stock)

@app.route('/admin/donors')
def admin_donors():
    """Admin dashboard to view all donors"""
    if donors_collection is None:
        return render_template('admin_donors.html', donors=[], blood_groups=[], error='Database is unavailable. Please try again later.')

    try:
        donors = list(donors_collection.find({}, {'_id': 0}).sort('timestamp', -1))
        blood_groups = sorted(list(set([d.get('blood_group') for d in donors if d.get('blood_group')])))
        return render_template('admin_donors.html', donors=donors, blood_groups=blood_groups)
    except Exception as e:
        return render_template('admin_donors.html', donors=[], blood_groups=[], error=str(e))

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
