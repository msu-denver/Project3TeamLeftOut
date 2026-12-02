# Description: Public landing page for CampusBoard.
# Author: Team Left Out (US1)

from flask import Blueprint, render_template


bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    """Show the public welcome page."""
    return render_template("index.html")
