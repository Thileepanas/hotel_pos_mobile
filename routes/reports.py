from datetime import datetime
from flask import Blueprint, render_template, request
from flask_login import login_required
from models import Bill

reports_bp = Blueprint('reports', __name__, url_prefix='/reports')

@reports_bp.route('/sales')
@login_required
def sales():
    today = datetime.now().date().isoformat()
    start = request.args.get('start', today)
    end = request.args.get('end', today)

    try:
        start_dt = datetime.strptime(start, '%Y-%m-%d')
        end_dt = datetime.combine(datetime.strptime(end, '%Y-%m-%d').date(), datetime.max.time())
    except ValueError:
        start = today
        end = today
        start_dt = datetime.strptime(start, '%Y-%m-%d')
        end_dt = datetime.combine(datetime.strptime(end, '%Y-%m-%d').date(), datetime.max.time())

    bills = Bill.query.filter(Bill.created_at.between(start_dt, end_dt)).order_by(Bill.created_at.desc()).all()

    total_sales = sum(b.total for b in bills)
    total_tax = sum(b.tax for b in bills)
    total_bills = len(bills)

    by_mode = {}
    for b in bills:
        mode = (b.payment_mode or 'cash').upper()
        by_mode[mode] = by_mode.get(mode, 0) + b.total

    item_sales = {}
    for b in bills:
        if b.order:
            for oi in b.order.items:
                name = oi.menu_item.name if oi.menu_item else 'Deleted Item'
                if name not in item_sales:
                    item_sales[name] = {'qty': 0, 'amount': 0.0}
                item_sales[name]['qty'] += oi.quantity
                item_sales[name]['amount'] += oi.subtotal

    sorted_items = sorted(item_sales.items(), key=lambda x: x[1]['amount'], reverse=True)

    return render_template('reports/sales.html',
                           bills=bills,
                           start=start,
                           end=end,
                           total_sales=total_sales,
                           total_tax=total_tax,
                           total_bills=total_bills,
                           by_mode=by_mode,
                           item_sales=sorted_items)