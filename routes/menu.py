from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from models import db, MenuItem

menu_bp = Blueprint('menu', __name__, url_prefix='/menu')

@menu_bp.route('/')
@login_required
def list_items():
    items = MenuItem.query.all()
    return render_template('menu/list.html', items=items)

@menu_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_item():
    if request.method == 'POST':
        name = request.form.get('name')
        category = request.form.get('category')
        price = float(request.form.get('price'))
        shortcut = request.form.get('shortcut', '').lower().strip()
        stock = int(request.form.get('stock', 0))
        
        new_item = MenuItem(name=name, category=category, price=price, shortcut=shortcut, stock=stock)
        db.session.add(new_item)
        db.session.commit()
        flash('Item added successfully!', 'success')
        return redirect(url_for('menu.list_items'))
        
    return render_template('menu/form.html', item=None)

@menu_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_item(id):
    item = MenuItem.query.get_or_404(id)
    if request.method == 'POST':
        item.name = request.form.get('name')
        item.category = request.form.get('category')
        item.price = float(request.form.get('price'))
        item.shortcut = request.form.get('shortcut', '').lower().strip()
        item.stock = int(request.form.get('stock', 0))
        
        db.session.commit()
        flash('Item updated!', 'success')
        return redirect(url_for('menu.list_items'))
        
    return render_template('menu/form.html', item=item)

@menu_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete_item(id):
    item = MenuItem.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    flash('Item deleted!', 'info')
    return redirect(url_for('menu.list_items'))