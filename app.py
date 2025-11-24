from flask import Flask, render_template, request, redirect, url_for, flash
from utils.db import get_db_connection
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip() or None
        created_at = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")

        if not name or not email:
            flash("Nombre y correo electrónico son obligatorios.", "error")
            return redirect(url_for("index"))

        try:
            with get_db_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT id FROM contacts WHERE email = %s", (email,))
                if cursor.fetchone():
                    flash("Correo ya registrado.", "error")
                    return redirect(url_for("index"))

                cursor.execute(
                    "INSERT INTO contacts (name, email, phone, created_at) VALUES (%s, %s, %s, %s)",
                    (name, email, phone, created_at)
                )
                conn.commit()

            flash("Contacto registrado correctamente.", "success")
            return redirect(url_for("contacts"))

        except Exception as e:
            print("Error DB:", e)
            flash("Error conectando con la base de datos.", "error")
            return redirect(url_for("index"))

    return render_template("index.html")


@app.route("/contacts")
def contacts():
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM contacts ORDER BY created_at DESC")
            contactos = cursor.fetchall()
    except Exception as e:
        print("Error DB:", e)
        contactos = []
        flash("No se pudo obtener la lista de contactos.", "error")
    
    return render_template("contacts.html", contacts=contactos)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

