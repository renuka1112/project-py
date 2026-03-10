# CaptureMoments Photography Booking Platform

A **Flask-based cloud photography booking platform** that connects clients with professional photographers. Built with vintage aesthetic design.

## Features

### For Clients
- ✓ User registration and authentication
- ✓ Browse photographers by specialization
- ✓ View photographer profiles and reviews
- ✓ Book photographers with available packages
- ✓ Manage bookings from personal dashboard
- ✓ Track upcoming and past bookings

### For Photographers
- ✓ Create and manage professional profiles
- ✓ Define custom photography packages
- ✓ Receive and manage booking requests
- ✓ Confirm or decline bookings
- ✓ View booking schedule and revenue
- ✓ Receive and display ratings/reviews

### Platform Features
- ✓ Responsive vintage-themed design
- ✓ User authentication with Flask-Login
- ✓ SQLite database (easily upgradeable to AWS DynamoDB)
- ✓ Real-time booking management
- ✓ Dashboard for both clients and photographers
- ✓ Search and filter photographers
- ✓ Pagination for photographer listings

## Technology Stack

- **Backend**: Flask 2.3.3
- **Database**: SQLite (Development) / AWS DynamoDB (Production)
- **Authentication**: Flask-Login
- **Frontend**: HTML5, CSS3 (Vintage Theme), JavaScript
- **ORM**: SQLAlchemy
- **Styling**: Vintage color palette with serif fonts

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or extract the project**
   ```bash
   cd "d:\project py"
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   copy .env.example .env
   # Edit .env file with your configuration
   ```

5. **Initialize the database**
   ```bash
   python populate_sample_data.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Access the application**
   - Open your browser and navigate to: `http://localhost:5000`

## Sample Login Credentials

### Clients
- **Username**: john_smith | **Password**: password123
- **Username**: jane_doe | **Password**: password123

### Photographers
- **Username**: photographer_sarah | **Password**: password123
- **Username**: photographer_mike | **Password**: password123
- **Username**: photographer_emma | **Password**: password123

## Project Structure

```
d:\project py\
├── app.py                          # Flask application factory
├── models.py                       # Database models
├── populate_sample_data.py         # Sample data script
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
│
├── routes/                         # Route blueprints
│   ├── main.py                    # Homepage and general routes
│   ├── auth.py                    # Authentication routes
│   ├── photographer.py            # Photographer routes
│   ├── booking.py                 # Booking routes
│   └── dashboard.py               # Dashboard routes
│
├── templates/                      # Jinja2 templates
│   ├── base.html                  # Base template with navbar/footer
│   ├── index.html                 # Homepage (logged out)
│   ├── index_logged_in.html       # Dashboard layout (logged in)
│   ├── about.html                 # About page
│   ├── contact.html               # Contact page
│   ├── how_it_works.html          # How it works page
│   ├── auth/
│   │   ├── login.html             # Login page
│   │   ├── register.html          # Registration page
│   │   └── profile.html           # User profile
│   ├── photographer/
│   │   ├── list.html              # Browse photographers
│   │   ├── detail.html            # Photographer profile
│   │   ├── setup_profile.html     # Edit photographer profile
│   │   └── manage_packages.html   # Manage packages
│   ├── booking/
│   │   ├── create.html            # Create booking
│   │   ├── detail.html            # View booking details
│   │   └── my_bookings.html       # List user bookings
│   ├── dashboard/
│   │   ├── client.html            # Client dashboard
│   │   ├── photographer.html      # Photographer dashboard
│   │   └── settings.html          # Account settings
│   └── components/
│       └── photographer_card.html # Reusable card component
│
└── static/                         # Static assets
    ├── css/
    │   └── style.css              # Vintage theme stylesheet
    └── js/
        └── script.js              # Client-side JavaScript
```

## Database Models

### User
- Stores client and photographer accounts
- Fields: username, email, password_hash, name, phone, is_photographer

### Photographer
- Professional profile for photographers
- Fields: bio, specialization, rate, experience, rating, bookings

### Package
- Photography packages defined by photographers
- Fields: name, description, price, duration, photos, editing

### Booking
- Booking requests and confirmations
- Fields: client, photographer, package, event info, status, price

### Review
- Client reviews of photographers
- Fields: booking, rating, comment

## Key Features Implementation

### Scenario 1: Efficient Booking System
- Clients can register and log in
- Browse photographers by specialization
- View packages and pricing
- Submit booking requests
- AWS EC2 ready for deployment

### Scenario 2: Centralized Booking Management
- All bookings stored in database
- Streamlined workflow from request to confirmation
- Complete booking history and tracking
- DynamoDB compatible data structure

### Scenario 3: Easy Access to Services
- Real-time photographer search
- Package filtering and comparison
- Availability checking
- Seamless user experience during peak seasons

## Styling & Theme

The application features a **vintage aesthetic** with:
- **Color Palette**: Warm browns, tans, and creams
- **Typography**: Playfair Display (headers) + Lora (body)
- **Design Elements**: Retro borders, classic cards, nostalgic touch
- **Responsive**: Works perfectly on desktop, tablet, and mobile

## Deployment

### For AWS EC2
1. Set up an EC2 instance with Python
2. Clone the repository
3. Install dependencies
4. Configure environment variables
5. Use Gunicorn for production:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

### For AWS DynamoDB
Update `app.py` configuration to use DynamoDB instead of SQLite for production scalability.

## Future Enhancements

- [ ] Payment integration (Stripe/PayPal)
- [ ] Email notifications
- [ ] Photo gallery for photographers
- [ ] Advanced search and filtering
- [ ] Rating and review system
- [ ] Invoice generation
- [ ] Mobile application
- [ ] Real-time chat with photographers
- [ ] Calendar integration
- [ ] AWS Lambda functions for event processing

## Contributing

Contributions are welcome! Please feel free to submit pull requests.

## License

This project is open source and available under the MIT License.

## Support

For support, please contact: info@capturemoments.com

---

**CaptureMoments** - Capture Your Memories 📸
