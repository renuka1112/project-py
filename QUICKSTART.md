# CaptureMoments - Quick Start Guide

## 🚀 Getting Started

CaptureMoments is a fully-featured Flask photography booking platform with a vintage theme. Follow these steps to get up and running.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Windows, Mac, or Linux

## Installation & Setup

### Option 1: Windows (Easiest)

1. **Navigate to the project folder**
   ```
   Open the "project py" folder in Windows Explorer
   Double-click run.bat
   ```

2. **Wait for the setup to complete**
   - Virtual environment will be created
   - Dependencies will be installed
   - Database will be initialized with sample data
   - Application will start automatically

3. **Access the application**
   - Open your browser
   - Go to: http://localhost:5000

### Option 2: Mac/Linux

1. **Open Terminal and navigate to the project**
   ```bash
   cd /path/to/project\ py
   chmod +x run.sh
   ./run.sh
   ```

2. **Access the application**
   - Open your browser
   - Go to: http://localhost:5000

### Option 3: Manual Setup (All Platforms)

1. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment**
   - **Windows**: `venv\Scripts\activate.bat`
   - **Mac/Linux**: `source venv/bin/activate`

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create database and sample data**
   ```bash
   python populate_sample_data.py
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

## Sample Login Credentials

The application comes with pre-loaded sample data:

### 👥 Client Accounts
- **Username**: john_smith | **Password**: password123
- **Username**: jane_doe | **Password**: password123

### 📷 Photographer Accounts
- **Username**: photographer_sarah | **Password**: password123 (Wedding specialist)
- **Username**: photographer_mike | **Password**: password123 (Corporate specialist)
- **Username**: photographer_emma | **Password**: password123 (Portrait specialist)

## Features to Explore

### As a Client
1. ✅ **Register/Login** - Create your account
2. ✅ **Browse Photographers** - View and filter photographers by specialization
3. ✅ **View Profiles** - Check photographer bio, rates, and packages
4. ✅ **Book Sessions** - Submit booking requests for your events
5. ✅ **Manage Bookings** - Track your upcoming and past bookings
6. ✅ **Dashboard** - View your booking statistics and upcoming events

### As a Photographer
1. ✅ **Setup Profile** - Add your bio, specialization, and rates
2. ✅ **Create Packages** - Define custom photography packages
3. ✅ **Manage Bookings** - View and confirm booking requests
4. ✅ **Dashboard** - Monitor your bookings and revenue
5. ✅ **View Statistics** - Track your total bookings and ratings

## Application Structure

```
project py/
├── app.py                      # Main Flask application
├── models.py                   # Database models
├── populate_sample_data.py     # Sample data script
├── requirements.txt            # Python dependencies
├── .env                        # Environment configuration
│
├── routes/                     # Route handlers
│   ├── main.py                # Homepage
│   ├── auth.py                # Login/Register
│   ├── photographer.py        # Photographer routes
│   ├── booking.py             # Booking routes
│   └── dashboard.py           # Dashboard routes
│
├── templates/                 # HTML templates
│   ├── base.html              # Base layout
│   ├── auth/                  # Auth pages
│   ├── photographer/          # Photographer pages
│   ├── booking/               # Booking pages
│   ├── dashboard/             # Dashboard pages
│   └── components/            # Reusable components
│
└── static/                    # CSS, JavaScript, Images
    ├── css/
    │   └── style.css          # Vintage theme styles
    └── js/
        └── script.js          # Client-side scripts
```

## Understanding the Three Scenarios

### Scenario 1: Efficient Booking System
- **How it works**: Login as a client → Browse photographers → View packages → Submit booking
- **Technology**: Flask backend efficiently processes requests, AWS EC2 ready infrastructure
- **Try it**: Login as `john_smith` and create a new booking

### Scenario 2: Centralized Booking Management
- **How it works**: All bookings stored in database → Photographer confirms → Centralized tracking
- **Technology**: SQLite database (DynamoDB compatible for AWS)
- **Try it**: Login as `photographer_sarah` and view pending bookings on dashboard

### Scenario 3: Easy Access to Services
- **How it works**: Real-time search → View availability → Immediate booking confirmation
- **Technology**: Responsive design works on all devices, handles concurrent users
- **Try it**: Use the search filters to find photographers by specialization

## Vintage Design Theme

The application features a beautiful **vintage aesthetic** with:
- 🎨 Warm color palette (browns, tans, creams)
- ✨ Elegant serif fonts (Playfair Display + Lora)
- 📐 Classic card-based layouts
- 📱 Fully responsive design

## Troubleshooting

### Port 5000 Already in Use
```bash
# Change the port in app.py line ~85:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Database Issues
```bash
# Reset the database:
rm photography_booking.db
python populate_sample_data.py
```

### Import Errors
```bash
# Reinstall dependencies:
pip install -r requirements.txt --force-reinstall
```

## Environment Configuration

Edit the `.env` file to customize:
- `SECRET_KEY` - Change for production
- `DATABASE_URL` - Change database location
- `FLASK_DEBUG` - Set to False in production

## Next Steps

1. **Create a new account** - Register as a client or photographer
2. **Explore the platform** - Browse photographers and create bookings
3. **Customize the theme** - Edit `static/css/style.css` for your colors
4. **Add more features** - Extend with payments, reviews, messaging, etc.

## Deployment to Production

### AWS EC2 Deployment
1. Launch an EC2 instance
2. Install Python and dependencies
3. Clone/upload the code
4. Use Gunicorn: `gunicorn -w 4 -b 0.0.0.0:5000 app:app`
5. Set up reverse proxy with Nginx
6. Configure SSL with Let's Encrypt

### Database Migration
Replace SQLite with DynamoDB by updating database configuration in `app.py`.

## Support & Resources

- 📚 **Flask Documentation**: https://flask.palletsprojects.com/
- 🗄️ **SQLAlchemy ORM**: https://www.sqlalchemy.org/
- 🌐 **Bootstrap CSS Framework**: https://getbootstrap.com/
- ☁️ **AWS Services**: https://aws.amazon.com/

## License

This project is open source and available for educational and commercial use.

---

**Happy Photography Booking! 📸**

For questions or support, contact: info@capturemoments.com
