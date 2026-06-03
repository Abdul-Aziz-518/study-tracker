from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Topic

bp = Blueprint('main', __name__)

@bp.route('/')
def home():
    topics = Topic.query.order_by(Topic.created_at.desc()).all()
    total = len(topics)
    completed = sum(1 for topic in topics if topic.completed)
    pending = total - completed

    return render_template(
        'home.html',
        topics=topics,
        total=total,
        completed=completed,
        pending=pending,
    )

@bp.route('/add', methods=['GET', 'POST'])
def add_topic_page():
    if request.method == 'POST':
        title = request.form.get('topic', '').strip()
        description = request.form.get('description', '').strip()

        if not title:
            flash('Please enter a topic name before saving.', 'error')
            return redirect(url_for('main.add_topic_page'))

        new_topic = Topic(title=title, description=description or None)
        db.session.add(new_topic)
        db.session.commit()

        flash('Topic added successfully.', 'success')
        return redirect(url_for('main.home'))

    return render_template('add_topic.html')

@bp.route('/topic/<int:topic_id>/edit', methods=['GET', 'POST'])
def edit_topic(topic_id):
    topic = Topic.query.get_or_404(topic_id)

    if request.method == 'POST':
        title = request.form.get('topic', '').strip()
        description = request.form.get('description', '').strip()

        if not title:
            flash('Topic name cannot be empty.', 'error')
            return redirect(url_for('main.edit_topic', topic_id=topic.id))

        topic.title = title
        topic.description = description or None
        db.session.commit()

        flash('Topic updated successfully.', 'success')
        return redirect(url_for('main.home'))

    return render_template('edit_topic.html', topic=topic)

@bp.route('/topic/<int:topic_id>/delete', methods=['POST'])
def delete_topic(topic_id):
    topic = Topic.query.get_or_404(topic_id)
    db.session.delete(topic)
    db.session.commit()
    flash('Topic removed.', 'success')
    return redirect(url_for('main.home'))

@bp.route('/topic/<int:topic_id>/toggle', methods=['POST'])
def toggle_topic(topic_id):
    topic = Topic.query.get_or_404(topic_id)
    topic.completed = not topic.completed
    db.session.commit()
    state = 'completed' if topic.completed else 'marked as pending'
    flash(f'Topic {state}.', 'success')
    return redirect(url_for('main.home'))