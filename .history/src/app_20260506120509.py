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


def sync_mhs_to_sqlserver(nim, nama, alamat):
    other = SqlMhs.query.get(nim)
    if other is None:
        other = SqlMhs(nim=nim, nama=nama, alamat=alamat)
    else:
        other.nama = nama
        other.alamat = alamat
    db.session.add(other)


def sync_mhs_to_postgres(nim, nama, alamat):
    other = Mhs.query.get(nim)
    if other is None:
        other = Mhs(nim=nim, nama=nama, alamat=alamat)
    else:
        other.nama = nama
        other.alamat = alamat
    db.session.add(other)


def sync_dosen_to_sqlserver(nip, nama, alamat):
    other = SqlDosen.query.get(nip)
    if other is None:
        other = SqlDosen(nip=nip, nama=nama, alamat=alamat)
    else:
        other.nama = nama
        other.alamat = alamat
    db.session.add(other)


def sync_dosen_to_postgres(nip, nama, alamat):
    other = Dosen.query.get(nip)
    if other is None:
        other = Dosen(nip=nip, nama=nama, alamat=alamat)
    else:
        other.nama = nama
        other.alamat = alamat
    db.session.add(other)


def sync_mkul_to_sqlserver(kodemk, namamk, sks, semester):
    other = SqlMkul.query.get(kodemk)
    if other is None:
        other = SqlMkul(kodemk=kodemk, namamk=namamk, sks=sks, semester=semester)
    else:
        other.namamk = namamk
        other.sks = sks
        other.semester = semester
    db.session.add(other)


def sync_mkul_to_postgres(kodemk, namamk, sks, semester):
    other = Mkul.query.get(kodemk)
    if other is None:
        other = Mkul(kodemk=kodemk, namamk=namamk, sks=sks, semester=semester)
    else:
        other.namamk = namamk
        other.sks = sks
        other.semester = semester
    db.session.add(other)


def sync_kuliah_to_sqlserver(nim, nip, kodemk, nilai):
    other = SqlKuliah.query.filter_by(nim=nim, nip=nip, kodemk=kodemk).first()
    if other is None:
        other = SqlKuliah(nim=nim, nip=nip, kodemk=kodemk, nilai=nilai)
    else:
        other.nilai = nilai
    db.session.add(other)


def sync_kuliah_to_postgres(nim, nip, kodemk, nilai):
    other = KuliahPg.query.filter_by(nim=nim, nip=nip, kodemk=kodemk).first()
    if other is None:
        other = KuliahPg(nim=nim, nip=nip, kodemk=kodemk, nilai=nilai)
    else:
        other.nilai = nilai
    db.session.add(other)


def delete_sql_mhs(nim):
    other = SqlMhs.query.get(nim)
    if other:
        db.session.delete(other)


def delete_postgres_mhs(nim):
    other = Mhs.query.get(nim)
    if other:
        db.session.delete(other)


def delete_sql_dosen(nip):
    other = SqlDosen.query.get(nip)
    if other:
        db.session.delete(other)


def delete_postgres_dosen(nip):
    other = Dosen.query.get(nip)
    if other:
        db.session.delete(other)


def delete_sql_mkul(kodemk):
    other = SqlMkul.query.get(kodemk)
    if other:
        db.session.delete(other)


def delete_postgres_mkul(kodemk):
    other = Mkul.query.get(kodemk)
    if other:
        db.session.delete(other)


def delete_sql_kuliah_by_values(nim, nip, kodemk):
    other = SqlKuliah.query.filter_by(nim=nim, nip=nip, kodemk=kodemk).first()
    if other:
        db.session.delete(other)


def delete_postgres_kuliah_by_values(nim, nip, kodemk):
    other = KuliahPg.query.filter_by(nim=nim, nip=nip, kodemk=kodemk).first()
    if other:
        db.session.delete(other)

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
    nim = request.form["nim"]
    nama = request.form["nama"]
    alamat = request.form["alamat"]
    m = Mhs(nim=nim, nama=nama, alamat=alamat)
    db.session.add(m)
    sync_mhs_to_sqlserver(nim, nama, alamat)
    db.session.commit()
    return redirect("/")


@app.route("/mhs/edit/<nim>", methods=["POST"])
def mhs_edit(nim):
    m = Mhs.query.get(nim)
    if m:
        m.nama = request.form["nama"]
        m.alamat = request.form["alamat"]
        sync_mhs_to_sqlserver(nim, m.nama, m.alamat)
        db.session.commit()
    return redirect("/")


@app.route("/mhs/delete/<nim>")
def mhs_delete(nim):
    m = Mhs.query.get(nim)
    if m:
        db.session.delete(m)
    delete_sql_mhs(nim)
    db.session.commit()
    return redirect("/")


@app.route("/dosen/add", methods=["POST"])
def dosen_add():
    nip = request.form["nip"]
    nama = request.form["nama"]
    alamat = request.form["alamat"]
    d = Dosen(nip=nip, nama=nama, alamat=alamat)
    db.session.add(d)
    sync_dosen_to_sqlserver(nip, nama, alamat)
    db.session.commit()
    return redirect("/")


@app.route("/dosen/edit/<nip>", methods=["POST"])
def dosen_edit(nip):
    d = Dosen.query.get(nip)
    if d:
        d.nama = request.form["nama"]
        d.alamat = request.form["alamat"]
        sync_dosen_to_sqlserver(nip, d.nama, d.alamat)
        db.session.commit()
    return redirect("/")


@app.route("/dosen/delete/<nip>")
def dosen_delete(nip):
    d = Dosen.query.get(nip)
    if d:
        db.session.delete(d)
    delete_sql_dosen(nip)
    db.session.commit()
    return redirect("/")


@app.route("/mkul/add", methods=["POST"])
def mkul_add():
    kodemk = request.form["kodemk"]
    namamk = request.form["namamk"]
    sks = request.form["sks"]
    semester = request.form["semester"]
    m = Mkul(kodemk=kodemk, namamk=namamk, sks=sks, semester=semester)
    db.session.add(m)
    sync_mkul_to_sqlserver(kodemk, namamk, sks, semester)
    db.session.commit()
    return redirect("/")


@app.route("/mkul/edit/<kodemk>", methods=["POST"])
def mkul_edit(kodemk):
    m = Mkul.query.get(kodemk)
    if m:
        m.namamk = request.form["namamk"]
        m.sks = request.form["sks"]
        m.semester = request.form["semester"]
        sync_mkul_to_sqlserver(kodemk, m.namamk, m.sks, m.semester)
        db.session.commit()
    return redirect("/")


@app.route("/mkul/delete/<kodemk>")
def mkul_delete(kodemk):
    m = Mkul.query.get(kodemk)
    if m:
        db.session.delete(m)
    delete_sql_mkul(kodemk)
    db.session.commit()
    return redirect("/")


@app.route("/kuliah/add", methods=["POST"])
def sql_kuliah_add():
    nim = request.form["nim"]
    nip = request.form["nip"]
    kodemk = request.form["kodemk"]
    nilai = request.form["nilai"]
    k = SqlKuliah(nim=nim, nip=nip, kodemk=kodemk, nilai=nilai)
    db.session.add(k)
    sync_kuliah_to_postgres(nim, nip, kodemk, nilai)
    db.session.commit()
    return redirect("/")


@app.route("/kuliah/edit/<id>", methods=["POST"])
def sql_kuliah_edit(id):
    k = SqlKuliah.query.get(id)
    if k:
        k.nim = request.form["nim"]
        k.nip = request.form["nip"]
        k.kodemk = request.form["kodemk"]
        k.nilai = request.form["nilai"]
        sync_kuliah_to_postgres(k.nim, k.nip, k.kodemk, k.nilai)
        db.session.commit()
    return redirect("/")


@app.route("/kuliah/delete/<id>")
def sql_kuliah_delete(id):
    k = SqlKuliah.query.get(id)
    if k:
        delete_postgres_kuliah_by_values(k.nim, k.nip, k.kodemk)
        db.session.delete(k)
    db.session.commit()
    return redirect("/")


@app.route("/kuliah_pg/add", methods=["POST"])
def kuliah_pg_add():
    nim = request.form["nim"]
    nip = request.form["nip"]
    kodemk = request.form["kodemk"]
    nilai = request.form["nilai"]
    k = KuliahPg(nim=nim, nip=nip, kodemk=kodemk, nilai=nilai)
    db.session.add(k)
    sync_kuliah_to_sqlserver(nim, nip, kodemk, nilai)
    db.session.commit()
    return redirect("/")


@app.route("/kuliah_pg/edit/<id>", methods=["POST"])
def kuliah_pg_edit(id):
    k = KuliahPg.query.get(id)
    if k:
        k.nim = request.form["nim"]
        k.nip = request.form["nip"]
        k.kodemk = request.form["kodemk"]
        k.nilai = request.form["nilai"]
        sync_kuliah_to_sqlserver(k.nim, k.nip, k.kodemk, k.nilai)
        db.session.commit()
    return redirect("/")


@app.route("/kuliah_pg/delete/<id>")
def kuliah_pg_delete(id):
    k = KuliahPg.query.get(id)
    if k:
        delete_sql_kuliah_by_values(k.nim, k.nip, k.kodemk)
        db.session.delete(k)
    db.session.commit()
    return redirect("/")


@app.route("/sql_mhs/add", methods=["POST"])
def sql_mhs_add():
    nim = request.form["nim"]
    nama = request.form["nama"]
    alamat = request.form["alamat"]
    m = SqlMhs(nim=nim, nama=nama, alamat=alamat)
    db.session.add(m)
    sync_mhs_to_postgres(nim, nama, alamat)
    db.session.commit()
    return redirect("/")


@app.route("/sql_mhs/edit/<nim>", methods=["POST"])
def sql_mhs_edit(nim):
    m = SqlMhs.query.get(nim)
    if m:
        m.nama = request.form["nama"]
        m.alamat = request.form["alamat"]
        sync_mhs_to_postgres(nim, m.nama, m.alamat)
        db.session.commit()
    return redirect("/")


@app.route("/sql_mhs/delete/<nim>")
def sql_mhs_delete(nim):
    m = SqlMhs.query.get(nim)
    if m:
        db.session.delete(m)
    delete_postgres_mhs(nim)
    db.session.commit()
    return redirect("/")


@app.route("/sql_dosen/add", methods=["POST"])
def sql_dosen_add():
    nip = request.form["nip"]
    nama = request.form["nama"]
    alamat = request.form["alamat"]
    d = SqlDosen(nip=nip, nama=nama, alamat=alamat)
    db.session.add(d)
    sync_dosen_to_postgres(nip, nama, alamat)
    db.session.commit()
    return redirect("/")


@app.route("/sql_dosen/edit/<nip>", methods=["POST"])
def sql_dosen_edit(nip):
    d = SqlDosen.query.get(nip)
    if d:
        d.nama = request.form["nama"]
        d.alamat = request.form["alamat"]
        sync_dosen_to_postgres(nip, d.nama, d.alamat)
        db.session.commit()
    return redirect("/")


@app.route("/sql_dosen/delete/<nip>")
def sql_dosen_delete(nip):
    d = SqlDosen.query.get(nip)
    if d:
        db.session.delete(d)
    delete_postgres_dosen(nip)
    db.session.commit()
    return redirect("/")


@app.route("/sql_mkul/add", methods=["POST"])
def sql_mkul_add():
    kodemk = request.form["kodemk"]
    namamk = request.form["namamk"]
    sks = request.form["sks"]
    semester = request.form["semester"]
    m = SqlMkul(kodemk=kodemk, namamk=namamk, sks=sks, semester=semester)
    db.session.add(m)
    sync_mkul_to_postgres(kodemk, namamk, sks, semester)
    db.session.commit()
    return redirect("/")


@app.route("/sql_mkul/edit/<kodemk>", methods=["POST"])
def sql_mkul_edit(kodemk):
    m = SqlMkul.query.get(kodemk)
    if m:
        m.namamk = request.form["namamk"]
        m.sks = request.form["sks"]
        m.semester = request.form["semester"]
        sync_mkul_to_postgres(kodemk, m.namamk, m.sks, m.semester)
        db.session.commit()
    return redirect("/")


@app.route("/sql_mkul/delete/<kodemk>")
def sql_mkul_delete(kodemk):
    m = SqlMkul.query.get(kodemk)
    if m:
        db.session.delete(m)
    delete_postgres_mkul(kodemk)
    db.session.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)