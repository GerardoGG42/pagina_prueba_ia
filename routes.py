from flask import Blueprint, render_template, request, redirect, url_for
from models import Post
from extensions import db

bp = Blueprint('main', __name__, template_folder='templates', static_folder='static')


@bp.route('/')
def index():
    posts = Post.query.order_by(Post.id.desc()).all()
    return render_template('index.html', posts=posts)


@bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        subtitle = request.form.get('subtitle', '').strip()
        content = request.form.get('content', '').strip()
        if not title:
            return render_template('post_form.html', error='El título es obligatorio')
        post = Post(title=title, subtitle=subtitle or None, content=content or None)
        db.session.add(post)
        db.session.commit()
        return redirect(url_for('main.index'))
    return render_template('post_form.html')
