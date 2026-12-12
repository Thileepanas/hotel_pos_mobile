from models import db, User, MenuItem

def seed_data():
    if User.query.first():
        print("Data already exists!")
        return

    admin = User(name='Samy', email='samy@hotel.com', role='admin')
    admin.set_password('samy@123')
    db.session.add(admin)

    items = [
        MenuItem(name='Chicken Biryani', category='Main', price=180, shortcut='b'),
        MenuItem(name='Veg Biryani', category='Main', price=150, shortcut='vb'),
        MenuItem(name='Masala Dosa', category='Breakfast', price=80, shortcut='md'),
        MenuItem(name='Filter Coffee', category='Beverage', price=30, shortcut='c'),
        MenuItem(name='Tea', category='Beverage', price=20, shortcut='t'),
    ]
    db.session.add_all(items)
    db.session.commit()
    print("✅ Seeded successfully! Login: samy@hotel.com / samy@123")