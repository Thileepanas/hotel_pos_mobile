from flask import Flask
from config import Config
from models import db, login_manager, User, MenuItem
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    from routes.auth import auth_bp
    from routes.main import main_bp
    from routes.menu import menu_bp
    from routes.orders import orders_bp
    from routes.billing import billing_bp
    from routes.reports import reports_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(menu_bp)
    app.register_blueprint(orders_bp)
    app.register_blueprint(billing_bp)
    app.register_blueprint(reports_bp)

    @app.context_processor
    def inject_globals():
        return dict(
            HOTEL_NAME=app.config['HOTEL_NAME'],
            HOTEL_ADDRESS=app.config['HOTEL_ADDRESS'],
            HOTEL_PHONE=app.config['HOTEL_PHONE'],
            HOTEL_GSTIN=app.config['HOTEL_GSTIN'],
            TAX_PERCENT=app.config['TAX_PERCENT'],
        )

    @app.template_filter('currency')
    def currency_filter(v):
        try:
            return f'₹{float(v):,.2f}'
        except:
            return '₹0.00'

    with app.app_context():
        db.create_all()
        
        if not User.query.first():
            admin = User(name='Samy', email='samy@hotel.com', role='admin')
            admin.set_password('samy@123')
            db.session.add(admin)

            items = [
                MenuItem(name='Chicken Biryani', category='Main', price=180, shortcut='b', stock=20),
                MenuItem(name='Veg Biryani', category='Main', price=150, shortcut='vb', stock=15),
                MenuItem(name='Masala Dosa', category='Breakfast', price=80, shortcut='md', stock=30),
                MenuItem(name='Filter Coffee', category='Beverage', price=30, shortcut='c', stock=50),
                MenuItem(name='Tea', category='Beverage', price=20, shortcut='t', stock=50),
            ]
            db.session.add_all(items)
            db.session.commit()

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)