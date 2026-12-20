from flask import Blueprint, render_template, request, jsonify, url_for
from flask_login import login_required
from models import db, MenuItem, Order, OrderItem

orders_bp = Blueprint('orders', __name__, url_prefix='/orders')

@orders_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new_order():
    if request.method == 'POST':
        data = request.get_json()
        if not data or not data.get('items'):
            return jsonify({'ok': False, 'error': 'Cart is empty'}), 400

        try:
            edit_id = data.get('edit_order_id')
            if edit_id:
                old_order = Order.query.get(edit_id)
                if old_order and not old_order.bill:
                    for oi in old_order.items:
                        if oi.menu_item:
                            oi.menu_item.stock += oi.quantity
                    db.session.delete(old_order)
                    db.session.flush()

            validated_items = []
            for item_data in data['items']:
                menu_item = MenuItem.query.get(item_data['id'])
                qty = int(item_data['qty'])
                if not menu_item:
                    raise ValueError('Invalid item')
                if menu_item.stock < qty:
                    raise ValueError(f'Only {menu_item.stock} left for {menu_item.name}')
                validated_items.append((menu_item, qty))

            order = Order(table_number=data.get('table_number', ''))
            db.session.add(order)
            db.session.flush()

            for menu_item, qty in validated_items:
                menu_item.stock -= qty
                order_item = OrderItem(
                    order_id=order.id,
                    menu_item_id=menu_item.id,
                    quantity=qty,
                    price=menu_item.price
                )
                db.session.add(order_item)

            order.order_number = f'ORD-{order.id:04d}'
            db.session.commit()
            return jsonify({'ok': True, 'redirect': url_for('billing.create_bill', order_id=order.id)})
        except Exception as e:
            db.session.rollback()
            return jsonify({'ok': False, 'error': str(e)}), 400

    items = MenuItem.query.all()
    categories = {}
    shortcuts_data = {}

    for item in items:
        categories.setdefault(item.category, []).append(item)
        if item.shortcut:
            shortcuts_data[item.shortcut.lower()] = {
                'id': item.id,
                'name': item.name,
                'price': item.price,
                'stock': item.stock
            }

    edit_id = request.args.get('edit')
    initial_cart = {}
    table_no = ''

    if edit_id:
        order_to_edit = Order.query.get(edit_id)
        if order_to_edit and not order_to_edit.bill:
            table_no = order_to_edit.table_number or ''
            for item in order_to_edit.items:
                initial_cart[item.menu_item_id] = {
                    'id': item.menu_item_id,
                    'name': item.menu_item.name,
                    'price': item.price,
                    'qty': item.quantity
                }

    return render_template('orders/new.html', categories=categories, initial_cart=initial_cart, table_no=table_no, edit_id=edit_id or '', shortcuts=shortcuts_data)