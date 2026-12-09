from flask import Blueprint, flash, redirect, render_template, request, url_for
from sqlalchemy import or_
from app import db
from app.models import Equipment

main = Blueprint("main", __name__)

@main.route("/", methods=["GET"])
def index():
    search = request.args.get("q", "").strip()
    query = Equipment.query
    if search:
        pattern = f"%{search}%"
        query = query.filter(or_(
            Equipment.name.ilike(pattern),
            Equipment.category.ilike(pattern),
            Equipment.serial_number.ilike(pattern),
            Equipment.location.ilike(pattern)
        ))
    equipment = query.order_by(Equipment.id.desc()).all()
    total = Equipment.query.count()
    available = Equipment.query.filter_by(status="Available").count()
    in_use = Equipment.query.filter_by(status="In use").count()
    return render_template(
        "index.html",
        equipment=equipment,
        search=search,
        total=total,
        available=available,
        in_use=in_use
    )

@main.route("/equipment/add", methods=["GET", "POST"])
def add_equipment():
    if request.method == "POST":
        data = _form_data()
        if not all(data.values()):
            flash("Veuillez remplir tous les champs.", "error")
            return render_template("form.html", equipment=None, values=data), 400
        if Equipment.query.filter_by(serial_number=data["serial_number"]).first():
            flash("Ce numéro de série existe déjà.", "error")
            return render_template("form.html", equipment=None, values=data), 400

        equipment = Equipment(**data)
        db.session.add(equipment)
        db.session.commit()
        flash("Équipement ajouté avec succès.", "success")
        return redirect(url_for("main.index"))
    return render_template("form.html", equipment=None, values={})

@main.route("/equipment/<int:equipment_id>/edit", methods=["GET", "POST"])
def edit_equipment(equipment_id):
    equipment = Equipment.query.get_or_404(equipment_id)
    if request.method == "POST":
        data = _form_data()
        if not all(data.values()):
            flash("Veuillez remplir tous les champs.", "error")
            return render_template("form.html", equipment=equipment, values=data), 400
        duplicate = Equipment.query.filter(
            Equipment.serial_number == data["serial_number"],
            Equipment.id != equipment.id
        ).first()
        if duplicate:
            flash("Ce numéro de série est déjà utilisé.", "error")
            return render_template("form.html", equipment=equipment, values=data), 400

        for key, value in data.items():
            setattr(equipment, key, value)
        db.session.commit()
        flash("Équipement modifié avec succès.", "success")
        return redirect(url_for("main.index"))
    return render_template("form.html", equipment=equipment, values={})

@main.route("/equipment/<int:equipment_id>/delete", methods=["POST"])
def delete_equipment(equipment_id):
    equipment = Equipment.query.get_or_404(equipment_id)
    db.session.delete(equipment)
    db.session.commit()
    flash("Équipement supprimé.", "success")
    return redirect(url_for("main.index"))

@main.route("/health", methods=["GET"])
def health():
    # Endpoint simple destiné à vérifier que l'application répond.
    return {"status": "ok"}, 200

def _form_data():
    return {
        "name": request.form.get("name", "").strip(),
        "category": request.form.get("category", "").strip(),
        "serial_number": request.form.get("serial_number", "").strip(),
        "location": request.form.get("location", "").strip(),
        "status": request.form.get("status", "").strip(),
    }
