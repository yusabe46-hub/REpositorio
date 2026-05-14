import sqlite3
import os
from datetime import date, datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "crm_energia.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_connection()
    c = conn.cursor()

    c.executescript("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            empresa TEXT,
            telefono TEXT,
            email TEXT,
            direccion TEXT,
            tipo_suministro TEXT DEFAULT 'luz',  -- luz | gas | ambos
            estado_comercial TEXT DEFAULT 'prospecto',  -- prospecto | negociacion | cerrado | perdido
            notas TEXT,
            fecha_alta TEXT DEFAULT CURRENT_DATE,
            cups TEXT
        );

        CREATE TABLE IF NOT EXISTS contratos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL REFERENCES clientes(id) ON DELETE CASCADE,
            tipo TEXT DEFAULT 'luz',  -- luz | gas
            compania TEXT,
            tarifa TEXT,
            potencia TEXT,
            precio_kwh REAL,
            fecha_inicio TEXT,
            fecha_vencimiento TEXT,
            estado TEXT DEFAULT 'activo',  -- activo | renovado | cancelado
            notas TEXT
        );

        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER REFERENCES clientes(id) ON DELETE SET NULL,
            titulo TEXT NOT NULL,
            descripcion TEXT,
            fecha_vencimiento TEXT,
            prioridad TEXT DEFAULT 'media',  -- alta | media | baja
            completada INTEGER DEFAULT 0,
            fecha_creacion TEXT DEFAULT CURRENT_DATE
        );
    """)

    conn.commit()
    conn.close()


# ── Clientes ──────────────────────────────────────────────────────────────────

def get_all_clientes(filtro="", estado=""):
    conn = get_connection()
    query = "SELECT * FROM clientes WHERE 1=1"
    params = []
    if filtro:
        query += " AND (nombre LIKE ? OR empresa LIKE ? OR telefono LIKE ? OR email LIKE ?)"
        params.extend([f"%{filtro}%"] * 4)
    if estado:
        query += " AND estado_comercial = ?"
        params.append(estado)
    query += " ORDER BY nombre"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows


def get_cliente(cliente_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM clientes WHERE id=?", (cliente_id,)).fetchone()
    conn.close()
    return row


def insert_cliente(data):
    conn = get_connection()
    conn.execute(
        """INSERT INTO clientes (nombre, empresa, telefono, email, direccion,
           tipo_suministro, estado_comercial, notas, cups)
           VALUES (:nombre, :empresa, :telefono, :email, :direccion,
           :tipo_suministro, :estado_comercial, :notas, :cups)""",
        data,
    )
    conn.commit()
    conn.close()


def update_cliente(cliente_id, data):
    conn = get_connection()
    conn.execute(
        """UPDATE clientes SET nombre=:nombre, empresa=:empresa, telefono=:telefono,
           email=:email, direccion=:direccion, tipo_suministro=:tipo_suministro,
           estado_comercial=:estado_comercial, notas=:notas, cups=:cups
           WHERE id=:id""",
        {**data, "id": cliente_id},
    )
    conn.commit()
    conn.close()


def delete_cliente(cliente_id):
    conn = get_connection()
    conn.execute("DELETE FROM clientes WHERE id=?", (cliente_id,))
    conn.commit()
    conn.close()


# ── Contratos ─────────────────────────────────────────────────────────────────

def get_contratos_by_cliente(cliente_id):
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM contratos WHERE cliente_id=? ORDER BY fecha_vencimiento",
        (cliente_id,),
    ).fetchall()
    conn.close()
    return rows


def get_contratos_proximos(dias=60):
    conn = get_connection()
    rows = conn.execute(
        """SELECT c.*, cl.nombre as cliente_nombre, cl.telefono, cl.email
           FROM contratos c JOIN clientes cl ON c.cliente_id = cl.id
           WHERE c.estado = 'activo'
             AND c.fecha_vencimiento IS NOT NULL
             AND c.fecha_vencimiento != ''
           ORDER BY c.fecha_vencimiento""",
    ).fetchall()
    conn.close()
    return rows


def insert_contrato(data):
    conn = get_connection()
    conn.execute(
        """INSERT INTO contratos (cliente_id, tipo, compania, tarifa, potencia,
           precio_kwh, fecha_inicio, fecha_vencimiento, estado, notas)
           VALUES (:cliente_id, :tipo, :compania, :tarifa, :potencia,
           :precio_kwh, :fecha_inicio, :fecha_vencimiento, :estado, :notas)""",
        data,
    )
    conn.commit()
    conn.close()


def update_contrato(contrato_id, data):
    conn = get_connection()
    conn.execute(
        """UPDATE contratos SET tipo=:tipo, compania=:compania, tarifa=:tarifa,
           potencia=:potencia, precio_kwh=:precio_kwh, fecha_inicio=:fecha_inicio,
           fecha_vencimiento=:fecha_vencimiento, estado=:estado, notas=:notas
           WHERE id=:id""",
        {**data, "id": contrato_id},
    )
    conn.commit()
    conn.close()


def delete_contrato(contrato_id):
    conn = get_connection()
    conn.execute("DELETE FROM contratos WHERE id=?", (contrato_id,))
    conn.commit()
    conn.close()


# ── Tareas ────────────────────────────────────────────────────────────────────

def get_all_tareas(solo_pendientes=False):
    conn = get_connection()
    query = """SELECT t.*, cl.nombre as cliente_nombre
               FROM tareas t LEFT JOIN clientes cl ON t.cliente_id = cl.id
               WHERE 1=1"""
    if solo_pendientes:
        query += " AND t.completada = 0"
    query += " ORDER BY t.completada, t.fecha_vencimiento, t.prioridad"
    rows = conn.execute(query).fetchall()
    conn.close()
    return rows


def insert_tarea(data):
    conn = get_connection()
    conn.execute(
        """INSERT INTO tareas (cliente_id, titulo, descripcion, fecha_vencimiento, prioridad)
           VALUES (:cliente_id, :titulo, :descripcion, :fecha_vencimiento, :prioridad)""",
        data,
    )
    conn.commit()
    conn.close()


def update_tarea(tarea_id, data):
    conn = get_connection()
    conn.execute(
        """UPDATE tareas SET cliente_id=:cliente_id, titulo=:titulo,
           descripcion=:descripcion, fecha_vencimiento=:fecha_vencimiento,
           prioridad=:prioridad, completada=:completada WHERE id=:id""",
        {**data, "id": tarea_id},
    )
    conn.commit()
    conn.close()


def toggle_tarea(tarea_id):
    conn = get_connection()
    conn.execute(
        "UPDATE tareas SET completada = CASE WHEN completada=1 THEN 0 ELSE 1 END WHERE id=?",
        (tarea_id,),
    )
    conn.commit()
    conn.close()


def delete_tarea(tarea_id):
    conn = get_connection()
    conn.execute("DELETE FROM tareas WHERE id=?", (tarea_id,))
    conn.commit()
    conn.close()


# ── Estadísticas dashboard ────────────────────────────────────────────────────

def get_stats():
    conn = get_connection()
    stats = {}
    stats["total_clientes"] = conn.execute("SELECT COUNT(*) FROM clientes").fetchone()[0]
    stats["clientes_activos"] = conn.execute(
        "SELECT COUNT(*) FROM clientes WHERE estado_comercial='cerrado'"
    ).fetchone()[0]
    stats["prospectos"] = conn.execute(
        "SELECT COUNT(*) FROM clientes WHERE estado_comercial='prospecto'"
    ).fetchone()[0]
    stats["contratos_activos"] = conn.execute(
        "SELECT COUNT(*) FROM contratos WHERE estado='activo'"
    ).fetchone()[0]
    stats["tareas_pendientes"] = conn.execute(
        "SELECT COUNT(*) FROM tareas WHERE completada=0"
    ).fetchone()[0]

    today = date.today().isoformat()
    stats["contratos_vencidos"] = conn.execute(
        "SELECT COUNT(*) FROM contratos WHERE estado='activo' AND fecha_vencimiento < ?",
        (today,),
    ).fetchone()[0]

    from datetime import timedelta
    d30 = (date.today() + timedelta(days=30)).isoformat()
    stats["vencen_30"] = conn.execute(
        "SELECT COUNT(*) FROM contratos WHERE estado='activo' AND fecha_vencimiento BETWEEN ? AND ?",
        (today, d30),
    ).fetchone()[0]

    d60 = (date.today() + timedelta(days=60)).isoformat()
    stats["vencen_60"] = conn.execute(
        "SELECT COUNT(*) FROM contratos WHERE estado='activo' AND fecha_vencimiento BETWEEN ? AND ?",
        (today, d60),
    ).fetchone()[0]

    # Pipeline
    for estado in ("prospecto", "negociacion", "cerrado", "perdido"):
        stats[f"pipeline_{estado}"] = conn.execute(
            "SELECT COUNT(*) FROM clientes WHERE estado_comercial=?", (estado,)
        ).fetchone()[0]

    conn.close()
    return stats
