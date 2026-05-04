from flask import Blueprint, render_template
bp=Blueprint('main',__name__)

@bp.route('/')
def home():
    return render_template('home.html')

@bp.route('/add')
def add_topic_page():
    return render_template('add_topic.html')