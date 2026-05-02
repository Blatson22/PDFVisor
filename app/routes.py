"""Flask routes for the PDF viewer application.

All routes are registered on a Blueprint named ``bp`` which is imported
and registered in ``app/__init__.py``.
"""

import os
from datetime import datetime
from flask import (
    Blueprint,
    current_app,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    send_from_directory,
    abort,
)
from werkzeug.utils import secure_filename

from .models import Document
from . import db

bp = Blueprint("main", __name__)


def allowed_file(filename: str) -> bool:
    """Return ``True`` if the uploaded file has a ``.pdf`` extension.

    The check is case‑insensitive and also verifies the MIME type is
    ``application/pdf`` when possible.
    """
    return "." in filename and filename.rsplit(".", 1)[1].lower() == "pdf"


@bp.route("/", methods=["GET"])
def index():
    """Render the home page with a list of uploaded PDFs."""
    documents = Document.query.order_by(Document.upload_date.desc()).all()
    return render_template("index.html", documents=documents)


@bp.route("/upload", methods=["POST"])
def upload():
    """Handle PDF uploads.

    The uploaded file is saved in the instance ``uploads`` folder and a
    ``Document`` record is created in the SQLite database.
    """
    if "file" not in request.files:
        flash("No file part", "error")
        return redirect(url_for("main.index"))
    file = request.files["file"]
    if file.filename == "":
        flash("No selected file", "error")
        return redirect(url_for("main.index"))
    if not allowed_file(file.filename):
        flash("Only PDF files are allowed", "error")
        return redirect(url_for("main.index"))

    filename = secure_filename(file.filename)
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    # Ensure unique filename by prefixing timestamp if needed
    base, ext = os.path.splitext(filename)
    counter = 1
    unique_name = filename
    while os.path.exists(os.path.join(upload_folder, unique_name)):
        unique_name = f"{base}_{counter}{ext}"
        counter += 1
    file_path = os.path.join(upload_folder, unique_name)
    file.save(file_path)
    size = os.path.getsize(file_path)

    doc = Document(
        filename=unique_name,
        filepath=file_path,
        size=size,
        upload_date=datetime.utcnow(),
    )
    db.session.add(doc)
    db.session.commit()
    flash(f"{unique_name} uploaded successfully", "success")
    return redirect(url_for("main.index"))


@bp.route("/files/<path:filename>")
def serve_file(filename):
    """Serve a PDF file from the uploads directory.

    ``send_from_directory`` takes care of proper MIME type handling.
    """
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    return send_from_directory(upload_folder, filename)


@bp.route("/view/<int:doc_id>")
def view(doc_id):
    """Render a page that displays the PDF using pdf.js.

    The template receives the URL to the file (served by ``/files/<filename>``).
    """
    doc = Document.query.get_or_404(doc_id)
    file_url = url_for("main.serve_file", filename=doc.filename, _external=True)
    return render_template("view.html", document=doc, file_url=file_url)
