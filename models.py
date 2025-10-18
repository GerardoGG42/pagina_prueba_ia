from extensions import db


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    subtitle = db.Column(db.String(200), nullable=True)
    content = db.Column(db.Text, nullable=True)

    def as_dict(self):
        return { 'id': self.id, 'title': self.title, 'subtitle': self.subtitle or '', 'content': self.content or '' }

