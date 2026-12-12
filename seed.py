from app import create_app
from models import db, User, MenuItem

def seed_data():
    app = create_app()
    with app.app_context():
        if User.query.first():
            print("Data already exists!")
            return

        # Create Admin User
        admin = User(name='Admin', email='admin@hotel.com', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)

        # Create Sample Menu
        items = [
            MenuItem(name='Chicken Biryani', category='Main', price=180, shortcut='b'),
            MenuItem(name='Veg Biryani', category='Main', price=150, shortcut='vb'),
            MenuItem(name='Masala Dosa', category='Breakfast', price=80, shortcut='md'),
            MenuItem(name='Filter Coffee', category='Beverage', price=30, shortcut='c'),
            MenuItem(name='Tea', category='Beverage', price=20, shortcut='t'),
        ]
        db.session.add_all(items)
        db.session.commit()
        print("✅ Seeded successfully! Login: admin@hotel.com / admin123")

if __name__ == '__main__':
    seed_data()