"""
Script to populate sample data into the CaptureMoments database
Run this after setting up the application to create test data
"""

from app import create_app, db
from datetime import datetime, timedelta

def populate_sample_data():
    app = create_app()
    
    # Import models AFTER app creation
    from models import User, Photographer, Package, Booking
    
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        print("Creating sample users and photographers...")
        
        # Create sample clients
        client1 = User(
            username='john_smith',
            email='john@example.com',
            first_name='John',
            last_name='Smith',
            phone='555-0101',
            is_photographer=False
        )
        client1.set_password('password123')
        
        client2 = User(
            username='jane_doe',
            email='jane@example.com',
            first_name='Jane',
            last_name='Doe',
            phone='555-0102',
            is_photographer=False
        )
        client2.set_password('password123')
        
        # Create sample photographers
        photo1_user = User(
            username='photographer_sarah',
            email='sarah@photography.com',
            first_name='Sarah',
            last_name='Wilson',
            phone='555-0201',
            is_photographer=True
        )
        photo1_user.set_password('password123')
        
        photo2_user = User(
            username='photographer_mike',
            email='mike@photography.com',
            first_name='Mike',
            last_name='Johnson',
            phone='555-0202',
            is_photographer=True
        )
        photo2_user.set_password('password123')
        
        photo3_user = User(
            username='photographer_emma',
            email='emma@photography.com',
            first_name='Emma',
            last_name='Brown',
            phone='555-0203',
            is_photographer=True
        )
        photo3_user.set_password('password123')
        
        db.session.add_all([client1, client2, photo1_user, photo2_user, photo3_user])
        db.session.commit()
        
        # Create photographer profiles
        photo1 = Photographer(
            user_id=photo1_user.id,
            bio='Experienced wedding and portrait photographer with 8 years in the industry. Specializing in capturing intimate moments and authentic emotions.',
            specialization='Wedding',
            hourly_rate=150.0,
            years_experience=8,
            portfolio_url='https://sarah-photography.com',
            availability='Weekends and evenings',
            rating=4.9,
            total_bookings=45
        )
        
        photo2 = Photographer(
            user_id=photo2_user.id,
            bio='Professional event photographer capturing corporate events, conferences, and gala parties. High-energy and detail-oriented approach.',
            specialization='Corporate',
            hourly_rate=120.0,
            years_experience=6,
            portfolio_url='https://mike-events.com',
            availability='Flexible schedule',
            rating=4.8,
            total_bookings=38
        )
        
        photo3 = Photographer(
            user_id=photo3_user.id,
            bio='Portrait specialist with a passion for capturing beautiful headshots and family portraits. Modern and classic styles available.',
            specialization='Portrait',
            hourly_rate=100.0,
            years_experience=5,
            portfolio_url='https://emma-portraits.com',
            availability='By appointment',
            rating=4.7,
            total_bookings=32
        )
        
        db.session.add_all([photo1, photo2, photo3])
        db.session.commit()
        
        print("Creating photography packages...")
        
        # Create packages for photographer 1 (Wedding)
        pkg1_1 = Package(
            photographer_id=photo1.id,
            name='Classic Wedding Package',
            description='Perfect for smaller weddings. Includes 8 hours of coverage and digital copies of all photos.',
            price=1200.0,
            duration_hours=8,
            included_photos=500,
            includes_editing=True
        )
        
        pkg1_2 = Package(
            photographer_id=photo1.id,
            name='Premium Wedding Package',
            description='Complete wedding day coverage including pre-wedding shots, ceremony, and reception.',
            price=2000.0,
            duration_hours=12,
            included_photos=800,
            includes_editing=True
        )
        
        pkg1_3 = Package(
            photographer_id=photo1.id,
            name='Bridal Shoot Package',
            description='Focused bridal portrait session with multiple location options.',
            price=600.0,
            duration_hours=3,
            included_photos=150,
            includes_editing=True
        )
        
        # Create packages for photographer 2 (Corporate)
        pkg2_1 = Package(
            photographer_id=photo2.id,
            name='Corporate Event Package',
            description='Professional event coverage for conferences, seminars, and networking events.',
            price=800.0,
            duration_hours=4,
            included_photos=300,
            includes_editing=True
        )
        
        pkg2_2 = Package(
            photographer_id=photo2.id,
            name='Full Day Corporate Coverage',
            description='Complete day coverage including setup, sessions, and reception.',
            price=1500.0,
            duration_hours=8,
            included_photos=600,
            includes_editing=True
        )
        
        # Create packages for photographer 3 (Portrait)
        pkg3_1 = Package(
            photographer_id=photo3.id,
            name='Headshot Session',
            description='Professional headshots for LinkedIn, business cards, and portfolios.',
            price=250.0,
            duration_hours=1,
            included_photos=50,
            includes_editing=True
        )
        
        pkg3_2 = Package(
            photographer_id=photo3.id,
            name='Family Portrait Session',
            description='Relaxed family portrait session including outfit changes and multiple locations.',
            price=450.0,
            duration_hours=2,
            included_photos=100,
            includes_editing=True
        )
        
        db.session.add_all([pkg1_1, pkg1_2, pkg1_3, pkg2_1, pkg2_2, pkg3_1, pkg3_2])
        db.session.commit()
        
        print("Creating sample bookings...")
        
        # Create sample bookings
        booking1 = Booking(
            client_id=client1.id,
            photographer_id=photo1.id,
            package_id=pkg1_1.id,
            event_type='Wedding',
            event_date=datetime.now() + timedelta(days=30),
            event_location='Grand Ballroom, Downtown',
            event_description='Wedding ceremony and reception for 150 guests',
            total_price=1200.0,
            status='confirmed',
            notes='Bride prefers candid shots'
        )
        
        booking2 = Booking(
            client_id=client2.id,
            photographer_id=photo3.id,
            package_id=pkg3_2.id,
            event_type='Family',
            event_date=datetime.now() + timedelta(days=14),
            event_location='Central Park',
            event_description='Family portrait session',
            total_price=450.0,
            status='pending',
            notes='Kids might be shy, go slow'
        )
        
        db.session.add_all([booking1, booking2])
        db.session.commit()
        
        print("✓ Sample data created successfully!")
        print("\nSample Login Credentials:")
        print("=" * 50)
        print("\nClients:")
        print("  Username: john_smith")
        print("  Password: password123")
        print("\n  Username: jane_doe")
        print("  Password: password123")
        print("\nPhotographers:")
        print("  Username: photographer_sarah")
        print("  Password: password123")
        print("\n  Username: photographer_mike")
        print("  Password: password123")
        print("\n  Username: photographer_emma")
        print("  Password: password123")
        print("=" * 50)

if __name__ == '__main__':
    populate_sample_data()
