from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models import db, Order, Bill
from config import Config

billing_bp = Blueprint('billing', __name__, url_prefix='/billing')

@billing_bp.route('/')
@login_required
def list_bills():
    bills = Bill.query.order_by(Bill.created_at.desc()).all()
    return render_template('billing/list.html', bills=bills)

@billing_bp.route('/create/<int:order_id>', methods=['GET', 'POST'])
@login_required
def create_bill(order_id):
    order = Order.query.get_or_404(order_id)
    
    if order.bill:
        return redirect(url_for('billing.print_bill', bill_id=order.bill.id))

    subtotal = order.total
    tax = round(subtotal * (Config.TAX_PERCENT / 100), 2)
    total = round(subtotal + tax, 2)

    if request.method == 'POST':
        payment_mode = request.form.get('payment_mode', 'cash')
        
        bill = Bill(
            bill_number=f'BILL-{order.id:04d}',
            order_id=order.id,
            subtotal=subtotal,
            tax=tax,
            total=total,
            payment_mode=payment_mode
        )
        db.session.add(bill)
        db.session.commit()
        
        return redirect(url_for('billing.print_bill', bill_id=bill.id))

    return render_template('billing/create.html', order=order, subtotal=subtotal, tax=tax, total=total)

@billing_bp.route('/print/<int:bill_id>')
@login_required
def print_bill(bill_id):
    bill = Bill.query.get_or_404(bill_id)
    return render_template('billing/print.html', bill=bill)

@billing_bp.route('/cancel/<int:bill_id>', methods=['POST'])
@login_required
def cancel_bill(bill_id):
    bill = Bill.query.get_or_404(bill_id)
    order = bill.order
    
    if order:
        for oi in order.items:
            if oi.menu_item:
                oi.menu_item.stock += oi.quantity
    
    db.session.delete(bill)
    db.session.delete(order)
    db.session.commit()
    
    flash('Bill cancelled successfully.', 'warning')
    return redirect(url_for('billing.list_bills'))