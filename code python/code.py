from flask import Flask, render_template, request, redirect
import mysql.connector
app = Flask(_name_)
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ecole"
    )
@app.route('/')
def index():
    db=get_db()
    cur=db.cursor(dictionary=True)
    cur.execute("""
                SELECT e.id,e.nom,e.prenom, s.nom_salle
                FROM eleves e
                JOIN salles s ON e.salle_id =s.id
                """)
    eleves=cur.fetchall()
    return render_template('index.html',eleves=eleves)

#        route pour ajouter un eleve
@app.route("/ajouter_eleve", methods=['GET', 'POST'])
def ajouter_eleve():
    db=get_db()
    cur=db.cursor(dictionary=True)  
    cur.execute("SELECT * FROM SALLES")
    salles=cur.fetchall()
    if request.method == 'POST':
        nom=request.form['nom']
        prenom=request.form['prenom']
        salle_id=request.form['salle_id']

        cur.execute("INSERT INTO eleves (nom,prenom,salle_id)VALUE (%s,%s,%s)",(nom, prenom,salle_id))
        db.commit()
        return redirect(url_for('index'))
    return render_template('ajouter_eleve.html', salles=salles)

#route pour les cours
@app.route('/cours')
def afficher_cours():
    db=get_db()
    cur=db.cursor(dictionary=true)
    cur.execute("SELECT*FROM cours")
    cours=cur.fetchall()
    def afficher_cours():
    cur=db.cursor(dictionary=True)
    cur.execute("SELECT * FROM cours")
    cours=cur.fetchall()
    return render_template('cours.html', cours=cours)

# route pour afficher les notes par eleve
@app.route('/notes/<int:eleve_id>')
def afficher_notes(eleve_id):
    db=get_db()
    cur=db.cursor(dictionary=True)

    cur.execute("""
        SELECT c.nom_cours, n.note
        FROM notes n
        JOIN cours c ON n.cours_id = c.id
        WHERE n.eleve_id = %s
    """, (eleve_id,))

    notes=cur.fetchall()
    return render_template('notes.html', notes=notes)