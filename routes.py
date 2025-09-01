from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from models import db, Poll, Option, Vote
from datetime import datetime, timedelta
from forms import CreatePollForm

main = Blueprint('main', __name__)

@main.route('/')
def index():
    polls = Poll.query.filter(Poll.expires_at > datetime.utcnow()).order_by(Poll.created_at.desc()).all()
    return render_template('index.html', polls=polls, now=datetime.utcnow())

@main.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = CreatePollForm()
    if form.validate_on_submit():
        poll = Poll(
            question=form.question.data,
            expires_at=datetime.utcnow() + timedelta(days=form.days.data),
            user_id=current_user.id
        )
        db.session.add(poll)
        
        for option_text in form.options.data:
            if option_text.strip():
                option = Option(text=option_text, poll=poll)
                db.session.add(option)
        
        db.session.commit()
        flash('Your poll has been created!', 'success')
        return redirect(url_for('main.index'))
    return render_template('create.html', form=form)

@main.route('/vote/<int:poll_id>', methods=['POST'])
@login_required
def vote(poll_id):
    option_id = request.form.get('option')
    if not option_id:
        flash('Please select an option', 'danger')
        return redirect(url_for('main.index'))
    
    # Check if user already voted in this poll
    existing_vote = Vote.query.join(Option).filter(
        Vote.user_id == current_user.id,
        Option.poll_id == poll_id
    ).first()
    
    if existing_vote:
        flash('You have already voted in this poll', 'danger')
        return redirect(url_for('main.index'))
    
    vote = Vote(user_id=current_user.id, option_id=option_id)
    db.session.add(vote)
    db.session.commit()
    flash('Your vote has been recorded!', 'success')
    return redirect(url_for('main.index'))