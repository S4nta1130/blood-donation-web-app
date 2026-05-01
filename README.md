# 🩸 Blood Donation Web Application

A professional, full-stack blood donation platform built with Flask, MongoDB, HTML5, CSS3, and JavaScript. Designed as a final year BCA project with modern UI/UX, responsive design, and comprehensive features for managing blood donation requests and donor information.

## 📋 Features

### ✅ Core Features
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Modern UI**: Hospital/NGO-style professional interface with smooth animations
- **Navigation System**: Complete multi-page website with proper routing
- **Donor Registration**: MongoDB-backed donor registration form with validation
- **Live Blood Stock**: Real-time blood availability data integration
- **Emergency Service**: 24/7 blood on-call service information
- **Admin Dashboard**: View and filter registered donors
- **Contact Management**: Contact form with database storage
- **Educational Content**: Blood facts, FAQs, and informational pages

### 🎨 Design & Animation
- Smooth page transitions and hover effects
- Fade-in animations on scroll (AOS library)
- Gradient backgrounds and modern color scheme
- Professional typography and spacing
- Loading animations and transitions

### 📱 Pages Included
1. **Home** - Hero banner, quick stats, donor registration CTA
2. **About Us** - Mission, vision, core values, team information
3. **Blood Facts** - Educational accordion with comprehensive information
4. **Blood on Call** - Emergency service details with hotline numbers
5. **Blood Donors** - Browse registered donors with blood group filter
6. **Services** - Complete list of services offered
7. **Gallery** - Photo gallery with hover effects
8. **Videos** - Embedded YouTube educational videos
9. **FAQ** - Collapsible accordion with common questions
10. **Contact Us** - Contact form with map integration
11. **Donor Registration** - Form to register new donors
12. **Blood Availability** - Live blood stock with state-wise data
13. **Admin Dashboard** - View and manage registered donors

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- MongoDB (local or Atlas)
- Modern web browser
- Git (optional)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:

```bash
pip install Flask==2.3.3
pip install pymongo==4.5.0
pip install requests==2.31.0
pip install beautifulsoup4==4.12.2
pip install python-dotenv==1.0.0
```

### Step 2: Setup MongoDB

#### Option A: Local MongoDB
```bash
# Install MongoDB Community Edition
# Windows: Download from https://www.mongodb.com/try/download/community
# Mac: brew install mongodb-community
# Linux: Follow official MongoDB docs

# Start MongoDB service
# Windows: mongod.exe
# Mac/Linux: mongod
```

#### Option B: MongoDB Atlas (Cloud)
1. Create account at https://www.mongodb.com/cloud/atlas
2. Create a cluster and database
3. Create a connection string
4. Update connection string in app.py (if needed)

### Step 3: Configure Database Connection

Edit `app.py` and ensure MongoDB connection is correct:

```python
client = MongoClient('mongodb://localhost:27017/')
# OR for MongoDB Atlas:
# client = MongoClient('YOUR_MONGODB_ATLAS_CONNECTION_STRING')
```

## 🎯 Running the Application

### Windows
```bash
python app.py
```

### Mac/Linux
```bash
python3 app.py
```

The application will start and be available at: **http://localhost:5000**

### Access Routes

| Page | URL |
|------|-----|
| Home | http://localhost:5000/ |
| About | http://localhost:5000/about |
| Blood Facts | http://localhost:5000/blood-facts |
| Blood on Call | http://localhost:5000/blood-on-call |
| Donors | http://localhost:5000/blood-donors |
| Services | http://localhost:5000/services |
| Gallery | http://localhost:5000/gallery |
| Videos | http://localhost:5000/videos |
| FAQ | http://localhost:5000/faq |
| Contact | http://localhost:5000/contact |
| Register Donor | http://localhost:5000/register-donor |
| Blood Availability | http://localhost:5000/blood-availability |
| Admin Dashboard | http://localhost:5000/admin/donors |

## 📁 Project Structure

```
blood-donation-website/
│
├── app.py                          # Flask backend application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
│
├── templates/                      # HTML templates
│   ├── base.html                   # Base template with navbar & footer
│   ├── home.html                   # Home page
│   ├── about.html                  # About us page
│   ├── blood_facts.html            # Blood facts & education
│   ├── blood_on_call.html          # Emergency service page
│   ├── donors.html                 # Browse donors page
│   ├── services.html               # Services page
│   ├── gallery.html                # Photo gallery
│   ├── videos.html                 # Educational videos
│   ├── faq.html                    # FAQ page
│   ├── contact.html                # Contact form page
│   ├── register_donor.html         # Donor registration form
│   ├── blood_availability.html     # Live blood stock
│   ├── admin_donors.html           # Admin dashboard
│   └── 404.html                    # Error page
│
├── static/
│   ├── css/
│   │   └── style.css               # Main stylesheet
│   ├── js/
│   │   └── script.js               # JavaScript functionality
│   └── images/                     # Image assets (currently using Unsplash)
│
```

## 🗄️ Database Schema

### Donors Collection
```json
{
  "name": "John Doe",
  "age": 30,
  "blood_group": "O+",
  "phone": "9876543210",
  "email": "john@example.com",
  "city": "Bangalore",
  "last_donation_date": "2024-01-15",
  "timestamp": "2024-03-25T10:30:00"
}
```

### Contacts Collection
```json
{
  "name": "Jane Smith",
  "email": "jane@example.com",
  "phone": "9876543211",
  "subject": "General Question",
  "message": "I want to donate blood...",
  "timestamp": "2024-03-25T10:30:00"
}
```

## 🎨 Color Scheme

- **Primary Red**: #e74c3c (Blood/Donation theme)
- **Dark Red**: #c0392b (Hover state)
- **Blue**: #3498db (Primary info)
- **Dark Blue**: #2c3e50 (Text)
- **Green**: #27ae60 (Success)
- **Gray**: #7f8c8d (Secondary text)
- **Light Gray**: #ecf0f1 (Borders)

## 📚 Key Technologies

### Frontend
- HTML5 - Semantic markup
- CSS3 - Modern styling with gradients and animations
- JavaScript - Interactive features
- AOS Library - Scroll animations
- Bootstrap Icons - Font Awesome icons

### Backend
- Flask - Web framework
- PyMongo - MongoDB driver
- Requests - HTTP requests for API calls
- BeautifulSoup4 - Web scraping (for blood stock)
- Python-dotenv - Environment variables

### Database
- MongoDB - NoSQL database
- Mongoose-like ODM with PyMongo

## 🔧 Configuration

### Environment Variables (Optional)
Create a `.env` file in the root directory:

```
FLASK_ENV=development
FLASK_DEBUG=True
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=blood_donation
```

### Flask Configuration
The app runs in debug mode by default for development. For production:

```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

## 🌐 Live Blood Stock Integration

The application fetches live blood stock data from government APIs:
- **Primary Source**: Official Raktkosh API
- **Fallback**: Mock data (25 blood group units per state)
- **Updates**: Data refreshes every 30 minutes

Data displayed includes:
- State-wise availability
- Blood group quantities (A+, A-, B+, B-, O+, O-, AB+, AB-)
- Stock status indicators (Available, Limited, Critical)

## 📱 Responsive Design

The website is fully responsive with breakpoints at:
- **Mobile**: < 480px
- **Tablet**: 481px - 768px
- **Desktop**: > 768px

All components adapt seamlessly across devices.

## ⚡ Performance Features

- Smooth scroll behavior
- Lazy loading images
- Debounced search and filter functions
- Cached animations
- Optimized CSS and JavaScript bundling

## 🐛 Error Handling

- 404 error page for non-existent routes
- Form validation with user-friendly error messages
- API error handling with user notifications
- Database connection error management

## 📊 Admin Dashboard Features

- View all registered donors
- Filter donors by blood group
- Export donor data to CSV
- Print donor reports
- Donor statistics and analytics
- Total blood collected calculation

## 🔐 Security Considerations

- Input validation for all forms
- Email validation
- Phone number validation
- MongoDB injection prevention (parameterized queries)
- CSRF protection ready (add if needed)

For production deployment, consider:
- HTTPS/SSL encryption
- Rate limiting
- CORS configuration
- User authentication
- Password hashing

## 📝 API Endpoints

### Donor Management
- `GET /blood-donors` - List all donors
- `POST /register-donor` - Register new donor
- `GET /admin/donors` - Admin dashboard

### Content Pages
- `GET /` - Home
- `GET /about` - About Us
- `GET /blood-facts` - Blood Facts
- `GET /services` - Services
- `GET /gallery` - Gallery
- `GET /videos` - Videos
- `GET /faq` - FAQ

### Utilities
- `GET /blood-availability` - Live blood stock
- `GET /api/blood-stock` - Blood stock API
- `POST /contact` - Contact form submission

## 🎓 Learning Resources

Great for learning:
- Flask basics and routing
- MongoDB CRUD operations
- HTML5 semantic elements
- CSS3 animations and responsive design
- JavaScript DOM manipulation
- Form validation
- API integration

## 🚀 Deployment Options

### Heroku
```bash
pip freeze > requirements.txt
git init
git add .
git commit -m "Initial commit"
heroku create your-app-name
git push heroku main
```

### AWS/Azure
- Use EC2/App Service with Python support
- Set up MongoDB Atlas for database
- Configure environment variables
- Deploy using Git or Docker

### Docker
Create a `Dockerfile`:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## 📈 Future Enhancements

- [ ] User authentication & login system
- [ ] Email notifications for blood requests
- [ ] SMS alerts for donors
- [ ] Mobile app (React Native)
- [ ] Payment integration for donations
- [ ] Advanced analytics dashboard
- [ ] Multi-language support
- [ ] Push notifications
- [ ] Real-time chat support
- [ ] Appointment scheduling system

## 🤝 Contributing

To contribute improvements:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Commit with clear messages
5. Push to your branch
6. Create a Pull Request

## 📄 License

This project is open source and available for educational purposes.

## 💡 Tips for Viva

1. **Run the application** and demonstrate all features
2. **Show the database** with registered donor records
3. **Explain the architecture** - Frontend, Backend, Database
4. **Highlight responsive design** on different screen sizes
5. **Demonstrate form validation** with invalid inputs
6. **Show blood stock integration** and real-time updates
7. **Explain security features** implemented
8. **Discuss scalability** and future enhancements

## 🆘 Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB service is running
- Check connection string in app.py
- Verify database name is correct

### Port Already in Use
```bash
# Change port in app.py
app.run(port=5001)
```

### Import Errors
```bash
# Reinstall all dependencies
pip install -r requirements.txt --upgrade
```

### Templates Not Loading
- Ensure `templates/` folder exists
- Check file names match route names
- Verify Jinja2 syntax is correct

## 📞 Support & Contact

For questions or issues:
- Review the code comments
- Check Flask documentation
- Refer to MongoDB docs
- See Jinja2 template docs

---

**Made with ❤️ for Blood Donation Awareness**

*Save lives through blood donation!* 🩸
