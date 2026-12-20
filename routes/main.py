from flask import Blueprint, render_template
from flask_login import login_required
from datetime import datetime
from models import Bill, MenuItem

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@login_required
def dashboard():
    today = datetime.now().date()
    start = datetime.combine(today, datetime.min.time())
    end = datetime.combine(today, datetime.max.time())

    today_bills = Bill.query.filter(Bill.created_at.between(start, end)).all()
    total_sales = sum(b.total for b in today_bills)
    total_orders = len(today_bills)

    recent_bills = Bill.query.order_by(Bill.created_at.desc()).limit(5).all()
    menu_items = MenuItem.query.order_by(MenuItem.stock.asc(), MenuItem.name.asc()).all()

    return render_template('dashboard.html',
                           total_sales=total_sales,
                           total_orders=total_orders,
                           recent_bills=recent_bills,
                           menu_items=menu_items)