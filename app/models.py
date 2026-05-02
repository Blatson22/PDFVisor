"""SQLAlchemy models for the PDF viewer application.

Only a single model is required for now: ``Document`` which stores basic
metadata about each uploaded PDF.
"""

from datetime import datetime
import os

from . import db


class Document(db.Model):
    __tablename__ = "documents"

    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    filepath = db.Column(db.String(1024), nullable=False, unique=True)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    size = db.Column(db.Integer, nullable=False)  # size in bytes

    def __repr__(self):
        return f"<Document {self.filename}>"

    @property
    def url(self):
        """Return the URL that can be used to access the file via Flask.
        The route ``/files/<filename>`` is defined in ``routes.py``.
        """
        return f"/files/{self.filename}"
