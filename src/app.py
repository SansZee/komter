from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:1234@100.85.34.124:5432/komter?sslmode=prefer"
app.config["SQLALCHEMY_BINDS"] = {
    "sqlserver": "mssql+pymssql://sa:basdat1234@100.68.247.19:1433/univ"
}

db = SQLAlchemy(app)

class Mhs(db.Model):
    __tablename__ = "tbmhs"
    nim = db.Column(db.String(10), primary_key=True)
    nama = db.Column(db.String(100))
    alamat = db.Column(db.String(100))

class Dosen(db.Model):
    __tablename__ = "tbdosen"
    nip = db.Column(db.String(10), primary_key=True)
    nama = db.Column(db.String(100))
    alamat = db.Column(db.String(100))

class Mkul(db.Model):
    __tablename__ = "tbmkul"
    kodemk = db.Column(db.String(10), primary_key=True)
    namamk = db.Column(db.String(100))
    sks = db.Column(db.Integer)
    semester = db.Column(db.Integer)

class KuliahPg(db.Model):
    __tablename__ = "tbkuliah"
    id = db.Column(db.Integer, primary_key=True)
    nim = db.Column(db.String(10))
    nip = db.Column(db.String(10))
    kodemk = db.Column(db.String(10))
    nilai = db.Column(db.Integer)

class SqlMhs(db.Model):
    __tablename__ = "TbMhs"
    __bind_key__ = "sqlserver"
    nim = db.Column(db.String(10), primary_key=True)
    nama = db.Column(db.String(100))
    alamat = db.Column(db.String(100))

class SqlDosen(db.Model):
    __tablename__ = "TbDosen"
    __bind_key__ = "sqlserver"
    nip = db.Column(db.String(10), primary_key=True)
    nama = db.Column(db.String(100))
    alamat = db.Column(db.String(100))

class SqlMkul(db.Model):
    __tablename__ = "TbMkul"
    __bind_key__ = "sqlserver"
    kodemk = db.Column(db.String(10), primary_key=True)
    namamk = db.Column(db.String(100))
    sks = db.Column(db.Integer)
    semester = db.Column(db.Integer)

class SqlKuliah(db.Model):
    __tablename__ = "TbKuliah"
    __bind_key__ = "sqlserver"
    id = db.Column(db.Integer, primary_key=True)
    nim = db.Column(db.String(10))
    nip = db.Column(db.String(10))
    kodemk = db.Column(db.String(10))
    nilai = db.Column(db.Integer)

@app.route("/")
def index():
    try:
        mhs = Mhs.query.all()
    except Exception as e:
        mhs = []
    try:
        dosen = Dosen.query.all()
    except Exception as e:
        dosen = []
    try:
        mkul = Mkul.query.all()
    except Exception as e:
        mkul = []
    try:
        sql_kuliah = SqlKuliah.query.all()
    except Exception as e:
        sql_kuliah = []
        print(f"SQL Server connection failed: {e}")
    try:
        kuliah_pg = KuliahPg.query.all()
    except Exception as e:
        kuliah_pg = []
    try:
        sql_mhs = SqlMhs.query.all()
    except Exception as e:
        sql_mhs = []
        print(f"SQL Server error: {e}")
    try:
        sql_dosen = SqlDosen.query.all()
    except Exception as e:
        sql_dosen = []
        print(f"SQL Server error: {e}")
    try:
        sql_mkul = SqlMkul.query.all()
    except Exception as e:
        sql_mkul = []
        print(f"SQL Server error: {e}")
    return render_template("index.html", mhs=mhs, dosen=dosen, mkul=mkul, kuliah_pg=kuliah_pg, sql_mhs=sql_mhs, sql_dosen=sql_dosen, sql_mkul=sql_mkul, sql_kuliah=sql_kuliah)


@app.route("/mhs/add", methods=["POST"])
def mhs_add():
    m = Mhs(nim=request.form["nim"], nama=request.form["nama"], alamat=request.form["alamat"])
    db.session.add(m)
    db.session.commit()
    return redirect("/")


@app.route("/mhs/edit/<nim>", methods=["POST"])
def mhs_edit(nim):
    m = Mhs.query.get(nim)
    m.nama = request.form["nama"]
    m.alamat = request.form["alamat"]
    db.session.commit()
    return redirect("/")


@app.route("/mhs/delete/<nim>")
def mhs_delete(nim):
    m = Mhs.query.get(nim)
    db.session.delete(m)
    db.session.commit()
    return redirect("/")


@app.route("/dosen/add", methods=["POST"])
def dosen_add():
    d = Dosen(nip=request.form["nip"], nama=request.form["nama"], alamat=request.form["alamat"])
    db.session.add(d)
    db.session.commit()
    return redirect("/")


@app.route("/dosen/edit/<nip>", methods=["POST"])
def dosen_edit(nip):
    d = Dosen.query.get(nip)
    d.nama = request.form["nama"]
    d.alamat = request.form["alamat"]
    db.session.commit()
    return redirect("/")


@app.route("/dosen/delete/<nip>")
def dosen_delete(nip):
    d = Dosen.query.get(nip)
    db.session.delete(d)
    db.session.commit()
    return redirect("/")


@app.route("/mkul/add", methods=["POST"])
def mkul_add():
    m = Mkul(kodemk=request.form["kodemk"], namamk=request.form["namamk"], sks=request.form["sks"], semester=request.form["semester"])
    db.session.add(m)
    db.session.commit()
    return redirect("/")


@app.route("/mkul/edit/<kodemk>", methods=["POST"])
def mkul_edit(kodemk):
    m = Mkul.query.get(kodemk)
    m.namamk = request.form["namamk"]
    m.sks = request.form["sks"]
    m.semester = request.form["semester"]
    db.session.commit()
    return redirect("/")


@app.route("/mkul/delete/<kodemk>")
def mkul_delete(kodemk):
    m = Mkul.query.get(kodemk)
    db.session.delete(m)
    db.session.commit()
    return redirect("/")


@app.route("/kuliah/add", methods=["POST"])
def sql_kuliah_add():
    k = SqlKuliah(nim=request.form["nim"], nip=request.form["nip"], kodemk=request.form["kodemk"], nilai=request.form["nilai"])
    db.session.add(k)
    db.session.commit()
    return redirect("/")


@app.route("/kuliah/edit/<id>", methods=["POST"])
def sql_kuliah_edit(id):
    k = SqlKuliah.query.get(id)
    k.nim = request.form["nim"]
    k.nip = request.form["nip"]
    k.kodemk = request.form["kodemk"]
    k.nilai = request.form["nilai"]
    db.session.commit()
    return redirect("/")


@app.route("/kuliah/delete/<id>")
def sql_kuliah_delete(id):
    k = SqlKuliah.query.get(id)
    db.session.delete(k)
    db.session.commit()
    return redirect("/")


@app.route("/kuliah_pg/add", methods=["POST"])
def kuliah_pg_add():
    k = KuliahPg(nim=request.form["nim"], nip=request.form["nip"], kodemk=request.form["kodemk"], nilai=request.form["nilai"])
    db.session.add(k)
    db.session.commit()
    return redirect("/")


@app.route("/kuliah_pg/edit/<id>", methods=["POST"])
def kuliah_pg_edit(id):
    k = KuliahPg.query.get(id)
    k.nim = request.form["nim"]
    k.nip = request.form["nip"]
    k.kodemk = request.form["kodemk"]
    k.nilai = request.form["nilai"]
    db.session.commit()
    return redirect("/")


@app.route("/kuliah_pg/delete/<id>")
def kuliah_pg_delete(id):
    k = KuliahPg.query.get(id)
    db.session.delete(k)
    db.session.commit()
    return redirect("/")


@app.route("/sql_mhs/add", methods=["POST"])
def sql_mhs_add():
    m = SqlMhs(nim=request.form["nim"], nama=request.form["nama"], alamat=request.form["alamat"])
    db.session.add(m)
    db.session.commit()
    return redirect("/")


@app.route("/sql_mhs/edit/<nim>", methods=["POST"])
def sql_mhs_edit(nim):
    m = SqlMhs.query.get(nim)
    m.nama = request.form["nama"]
    m.alamat = request.form["alamat"]
    db.session.commit()
    return redirect("/")


@app.route("/sql_mhs/delete/<nim>")
def sql_mhs_delete(nim):
    m = SqlMhs.query.get(nim)
    db.session.delete(m)
    db.session.commit()
    return redirect("/")


@app.route("/sql_dosen/add", methods=["POST"])
def sql_dosen_add():
    d = SqlDosen(nip=request.form["nip"], nama=request.form["nama"], alamat=request.form["alamat"])
    db.session.add(d)
    db.session.commit()
    return redirect("/")


@app.route("/sql_dosen/edit/<nip>", methods=["POST"])
def sql_dosen_edit(nip):
    d = SqlDosen.query.get(nip)
    d.nama = request.form["nama"]
    d.alamat = request.form["alamat"]
    db.session.commit()
    return redirect("/")


@app.route("/sql_dosen/delete/<nip>")
def sql_dosen_delete(nip):
    d = SqlDosen.query.get(nip)
    db.session.delete(d)
    db.session.commit()
    return redirect("/")


@app.route("/sql_mkul/add", methods=["POST"])
def sql_mkul_add():
    m = SqlMkul(kodemk=request.form["kodemk"], namamk=request.form["namamk"], sks=request.form["sks"], semester=request.form["semester"])
    db.session.add(m)
    db.session.commit()
    return redirect("/")


@app.route("/sql_mkul/edit/<kodemk>", methods=["POST"])
def sql_mkul_edit(kodemk):
    m = SqlMkul.query.get(kodemk)
    m.namamk = request.form["namamk"]
    m.sks = request.form["sks"]
    m.semester = request.form["semester"]
    db.session.commit()
    return redirect("/")


@app.route("/sql_mkul/delete/<kodemk>")
def sql_mkul_delete(kodemk):
    m = SqlMkul.query.get(kodemk)
    db.session.delete(m)
    db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)