from flask import Blueprint
bp=Blueprint('main',__name__)

@bp.route('/')
def home():
    return "<h1>Study Tracker is now active.. </h1><h2><p>YUP HERE WE GO</p></h2>"
