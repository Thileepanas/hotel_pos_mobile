from flask import Blueprint, render_template
from flask_login import login_required
from datetime import datetime
from models import Bill, Order, db
from sqlalchemy import func

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@login_required
def dashboard():
    today = datetime.now().date()
    start = datetime.combine(today, datetime.min.time())
    end = datetime.combine(today, datetime.max.time())

    # Stats
    today_bills = Bill.query.filter(Bill.created_at.between(start, end)).all()
    total_sales = sum(b.total for b in today_bills)
    total_orders = len(today_bills)
    
    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(5).all()

    return render_template('dashboard.html', 
                           total_sales=total_sales, 
                           total_orders=total_orders,
                           recent_orders=recent_orders)