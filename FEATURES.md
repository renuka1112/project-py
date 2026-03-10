# CaptureMoments Platform - Complete Feature Documentation

## Overview

CaptureMoments is a cloud-based photograph booking platform that solves the challenge of connecting clients with professional photographers. Built with Flask, it provides a seamless experience for both clients and photographers.

## Core Scenarios Addressed

### Scenario 1: Efficient Booking System for Clients ✅

**Problem**: Manual booking process was inefficient and error-prone

**Solution Implemented**:
- 🔐 **User Registration & Login**: Secure authentication system
- 🔍 **Photographer Discovery**: Browse and filter by specialization
- 📋 **Easy Booking**: Simple form to submit booking requests
- 📊 **Real-time Processing**: Flask backend handles concurrent requests
- ☁️ **Cloud Infrastructure**: AWS EC2 ready for high-volume load
- 💻 **Responsive UI**: Works on all devices

**How to Use**:
1. Register as a client
2. Navigate to "Browse Photographers"
3. Filter by event type or photographer specialty
4. View photographer details and available packages
5. Click "Book This Package"
6. Fill in event details and submit
7. Track booking from dashboard

---

### Scenario 2: Centralized Booking Management 📊

**Problem**: No single source of truth for booking information

**Solution Implemented**:
- 🗄️ **Centralized Database**: All data in single SQLAlchemy database
- 📋 **Booking Workflow**: Request → Review → Confirm → Complete
- 👨‍💼 **Admin Dashboard**: Photographers manage their bookings
- 📈 **Analytics**: Track bookings, revenue, ratings
- 📱 **Real-time Updates**: Instant booking status changes
- 🔔 **Notifications Ready**: Infrastructure for alerts

**Database Tables**:
```
✓ Users (clients & photographers)
✓ Photographers (profiles with ratings)
✓ Packages (customizable offerings)
✓ Bookings (booking records with status)
✓ Reviews (ratings & feedback)
```

**Key Features**:
- Booking status tracking (pending, confirmed, completed, cancelled)
- Complete booking history
- Revenue calculation
- Photographer performance metrics
- Client preference tracking

---

### Scenario 3: Easy Access to Photography Services 🎯

**Problem**: Difficult to find available photographers and compare services

**Solution Implemented**:
- ⚡ **Real-time Data**: Django ORM with efficient queries
- 🔍 **Advanced Search**: Filter by specialization, rating, availability
- 📦 **Package Comparison**: View and compare photography packages
- 📅 **Availability Check**: See photographer availability before booking
- 🌐 **Responsive Design**: Seamless experience on desktop, tablet, mobile
- 👥 **Concurrent Users**: Handles multiple simultaneous users

**Search Capabilities**:
- Filter by photography specialty (Wedding, Portrait, Corporate, etc.)
- Search by photographer name or bio
- Sort by rating or hourly rate
- Pagination for browsing large photographer lists

---

## Complete Feature List

### 👤 Authentication & User Management

**Client Features**:
- User registration with email validation
- Secure login/logout
- Profile management
- Account settings
- Password security (SHA256 hashing)

**Photographer Features**:
- Registration as professional photographer
- Professional profile setup
- Portfolio URL integration
- Experience tracking
- Specialization selection

### 📸 Photographer Management

**Client View**:
- Browse all photographers
- View photographer profiles
- Check ratings and reviews
- See years of experience
- View portfolio samples
- Compare hourly rates

**Photographer Features**:
- Setup professional profile
- Custom bio and portfolio link
- Specialization selection (Wedding, Portrait, Corporate, Events, Fashion, Sports, Landscape, Other)
- Hourly rate setting
- Years of experience tracking
- Availability calendar/notes
- Rating management
- Booking statistics

### 📦 Package Management

**Photographer Features**:
- Create custom packages (e.g., Basic, Premium, Deluxe)
- Set package pricing
- Define duration in hours
- Specify number of photos included
- Include/exclude editing
- Package descriptions

**Client View**:
- View all available packages
- Compare package features
- See pricing and inclusions
- Quick package booking

### 📅 Booking System

**Booking Creation**:
- Select photographer and package
- Choose event type
- Set event date and time
- Specify event location
- Add event description
- Include special requests/notes
- Automatic price calculation

**Booking Management**:
- View booking details
- Track booking status
- Cancel bookings (before event)
- View booking history
- Receive booking confirmation
- Upcoming events dashboard

**Photographer Actions**:
- Review pending requests
- Confirm/decline bookings
- View confirmed bookings
- Track upcoming events
- Cancel if necessary

### 📊 Dashboard & Analytics

**Client Dashboard**:
- Booking statistics (total, upcoming, completed)
- Total amount spent
- Upcoming bookings preview
- Quick access to bookings
- Account settings

**Photographer Dashboard**:
- Pending booking requests (highlighted)
- Confirmed upcoming bookings
- Completed bookings count
- Total revenue earned
- Average rating
- Profile status indicators
- Quick action buttons

### 🎨 User Interface

**Vintage Theme Design**:
- Elegant serif typography (Playfair Display + Lora)
- Warm vintage color palette
  - Primary Brown: #8b7355
  - Accent: #c9ada7
  - Cream: #f5f1ee
- Classic card layouts
- Professional styling
- Responsive mobile design

**Navigation**:
- Clean top navigation bar
- Role-based menu items
- Quick access buttons
- Footer with links and info

### 🔒 Security Features

- User authentication with Flask-Login
- Password hashing (SHA256)
- Secure session management
- User authorization checks
- SQL injection prevention (SQLAlchemy ORM)
- CSRF protection ready

### 📱 Responsive Design

- Desktop view (1200px+)
- Tablet view (768px - 1199px)
- Mobile view (<768px)
- Touch-friendly buttons
- Optimized layouts

---

## Database Schema

### User Table
```sql
users:
  - id (Primary Key)
  - username (unique)
  - email (unique)
  - password_hash
  - first_name, last_name
  - phone
  - is_photographer (Boolean)
  - created_at
```

### Photographer Table
```sql
photographers:
  - id (Primary Key)
  - user_id (Foreign Key)
  - bio, specialization
  - hourly_rate, years_experience
  - portfolio_url, availability
  - rating, total_bookings
  - created_at, updated_at
```

### Package Table
```sql
packages:
  - id (Primary Key)
  - photographer_id (Foreign Key)
  - name, description, price
  - duration_hours
  - included_photos
  - includes_editing
  - created_at
```

### Booking Table
```sql
bookings:
  - id (Primary Key)
  - client_id, photographer_id, package_id (Foreign Keys)
  - event_type, event_date, event_location
  - event_description
  - status (pending/confirmed/completed/cancelled)
  - total_price, notes
  - created_at, updated_at
```

### Review Table
```sql
reviews:
  - id (Primary Key)
  - booking_id, photographer_id, client_id (Foreign Keys)
  - rating (1-5 stars)
  - comment
  - created_at
```

---

## API Routes

### Main Routes
- `GET /` - Homepage
- `GET /about` - About page
- `GET /contact` - Contact page
- `GET /how-it-works` - How it works guide

### Authentication Routes
- `GET/POST /auth/register` - User registration
- `GET/POST /auth/login` - User login
- `GET /auth/logout` - User logout
- `GET /auth/profile` - View user profile

### Photographer Routes
- `GET /photographers/` - Browse photographers (with pagination)
- `GET /photographers/<id>` - View photographer profile
- `GET/POST /photographers/setup` - Setup photographer profile
- `GET/POST /photographers/<id>/packages` - Manage packages

### Booking Routes
- `GET/POST /bookings/new/<photographer_id>` - Create booking
- `GET /bookings/<id>` - View booking details
- `POST /bookings/<id>/confirm` - Confirm booking
- `POST /bookings/<id>/cancel` - Cancel booking
- `GET /bookings/my-bookings` - View user's bookings

### Dashboard Routes
- `GET /dashboard/` - Dashboard redirect
- `GET /dashboard/client` - Client dashboard
- `GET /dashboard/photographer` - Photographer dashboard
- `GET/POST /dashboard/settings` - Account settings

---

## Technology Stack

| Component | Technology |
|-----------|------------|
| Backend | Flask 2.3.3 |
| Database | SQLite (Dev) / DynamoDB (Prod) |
| ORM | SQLAlchemy |
| Authentication | Flask-Login |
| Templating | Jinja2 |
| Styling | CSS3 + Vintage Theme |
| Frontend | HTML5 + Vanilla JavaScript |
| Hosting | AWS EC2 compatible |

---

## Sample Data

### Pre-loaded Photographers

1. **Sarah Wilson** (photographer_sarah)
   - Specialization: Wedding
   - Rate: $150/hour
   - Experience: 8 years
   - Rating: 4.9/5

2. **Mike Johnson** (photographer_mike)
   - Specialization: Corporate
   - Rate: $120/hour
   - Experience: 6 years
   - Rating: 4.8/5

3. **Emma Brown** (photographer_emma)
   - Specialization: Portrait
   - Rate: $100/hour
   - Experience: 5 years
   - Rating: 4.7/5

### Pre-loaded Clients

1. **John Smith** (john_smith)
   - Can create bookings
   - Can manage their bookings

2. **Jane Doe** (jane_doe)
   - Can create bookings
   - Can manage their bookings

---

## How It Addresses the Original Challenges

| Challenge | CaptureMoments Solution |
|-----------|----------------------|
| Manual booking process | Interactive web platform with forms |
| Inefficient workflow | Streamlined booking workflow |
| Prone to errors | Database validation & error handling |
| Scheduling conflicts | Real-time availability checking |
| Customer dissatisfaction | Easy searching & booking confirmation |
| Photographer scheduling | Dedicated photographer dashboard |
| Data management | Centralized database in DynamoDB-compatible format |

---

## Deployment Options

### Local Development
```bash
python app.py
# Access at http://localhost:5000
```

### Production with Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### AWS EC2
1. Launch EC2 instance
2. Install Python, Flask, dependencies
3. Configure security groups
4. Set up reverse proxy with Nginx
5. Enable SSL with Let's Encrypt

### Database Scaling
- **Development**: SQLite (file-based)
- **Production**: AWS DynamoDB (scalable, managed)

---

## Future Enhancement Possibilities

- 💳 Payment processing (Stripe/PayPal)
- 📧 Email notifications
- 💬 Real-time chat
- ⭐ Review & rating system
- 📸 Photo gallery
- 🗓️ Calendar integration
- 📱 Mobile app
- 🔔 Push notifications
- 📊 Advanced analytics
- 🤖 AI-based recommendations

---

## Support & Documentation

- **README.md** - Project overview
- **QUICKSTART.md** - Getting started guide
- **Flask Docs**: https://flask.palletsprojects.com/
- **SQLAlchemy Docs**: https://www.sqlalchemy.org/

---

**CaptureMoments - Capture Your Memories** 📸
