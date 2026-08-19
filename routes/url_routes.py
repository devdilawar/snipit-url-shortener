import random
import string

from flask import Blueprint, current_app, jsonify, redirect, render_template, request

from models.url import URL, db

url_bp = Blueprint('url_bp', __name__)


def generate_short_code(length=6):
    """Random unique alphanumeric code jo pehle se database mein exist nahi karta."""
    chars = string.ascii_letters + string.digits
    while True:
        code = ''.join(random.choices(chars, k=length))
        if not URL.query.filter_by(short_code=code).first():
            return code


@url_bp.route('/')
def index():
    return render_template('index.html')


@url_bp.route('/links')
def my_links():
    urls = URL.query.order_by(URL.created_at.desc()).all()
    return render_template('links.html', urls=urls, base_url=current_app.config['BASE_URL'])


@url_bp.route('/stats')
def stats():
    urls = URL.query.all()
    total_links = len(urls)
    total_clicks = sum(u.clicks for u in urls)
    avg_clicks = round(total_clicks / total_links, 1) if total_links else 0
    top_links = URL.query.order_by(URL.clicks.desc()).limit(5).all()

    return render_template(
        'stats.html',
        total_links=total_links,
        total_clicks=total_clicks,
        avg_clicks=avg_clicks,
        top_links=top_links,
        base_url=current_app.config['BASE_URL'],
    )


@url_bp.route('/about')
def about():
    return render_template('about.html')


@url_bp.route('/shorten', methods=['POST'])
def shorten():
    data = request.get_json(silent=True) or {}
    original_url = data.get('original_url', '').strip()

    if not original_url:
        return jsonify({'error': 'URL is required'}), 400

    # Agar user ne https:// nahi likha to add kar do
    if not original_url.startswith(('http://', 'https://')):
        original_url = 'https://' + original_url

    # Agar ye URL pehle se shorten ho chuka hai, wahi purana code wapas de do
    existing = URL.query.filter_by(original_url=original_url).first()
    if existing:
        short_url = f"{current_app.config['BASE_URL']}/{existing.short_code}"
        return jsonify({'short_url': short_url, 'short_code': existing.short_code})

    code_length = current_app.config.get('SHORT_CODE_LENGTH', 6)
    short_code = generate_short_code(code_length)

    new_entry = URL(original_url=original_url, short_code=short_code)
    db.session.add(new_entry)
    db.session.commit()

    short_url = f"{current_app.config['BASE_URL']}/{short_code}"
    return jsonify({'short_url': short_url, 'short_code': short_code})


@url_bp.route('/<short_code>')
def redirect_to_url(short_code):
    url_entry = URL.query.filter_by(short_code=short_code).first()

    if url_entry:
        url_entry.clicks += 1
        db.session.commit()
        return redirect(url_entry.original_url)

    return render_template('404.html'), 404