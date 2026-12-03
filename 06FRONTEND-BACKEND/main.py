from fastapi import FastAPI, HTTPException
import mysql.connector
from pydantic import BaseModel
from enum import Enum
from fastapi.middleware.cors import CORSMiddleware
import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def connectar_bd():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="gestor_flota_db"
    )

# LLISTAR ELS VEHICLES
@app.get("/vehicles")
def llistar_vehicles():
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor(dictionary=True)
        cursor.execute("SELECT * FROM VEHICLES")
        resultats = cursor.fetchall()
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")
    finally:
        cursor.close()
        connexio.close()

    return resultats

# LLISTAR ELS CONDUCTORS
@app.get("/conductors")
def llistar_conductors():
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor(dictionary=True)
        cursor.execute("SELECT * FROM CONDUCTORS")
        resultats = cursor.fetchall()
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")
    finally:
        cursor.close()
        connexio.close()

    return resultats

# LLISTAR ELS MANTENIMENTS
@app.get("/manteniments")
def llistar_manteniments():
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor(dictionary=True)
        cursor.execute("SELECT * FROM MANTENIMENTS JOIN VEHICLES USING (VEHICLE_ID)")
        resultats = cursor.fetchall()
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")
    finally:
        cursor.close()
        connexio.close()

    return resultats

# CERCAR UN MANTENIMENT D'UN VEHICLE EN CONCRET
@app.get("/manteniments/{vehicle_id}")
def cercar_manteniment(vehicle_id: int):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor(dictionary=True)
        sql = "SELECT * FROM MANTENIMENTS WHERE VEHICLE_ID = %s"
        cursor.execute(sql, (vehicle_id,))
        resultat = cursor.fetchall()

        if not resultat:
            raise HTTPException(status_code=404, detail=f"Vehicle {vehicle_id} no te cap manteniment o no existeix.")
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")
    finally:
        cursor.close()
        connexio.close()

    return resultat

# LLISTAR LES RESERVES
@app.get("/reserves")
def llistar_reserves():
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor(dictionary=True)
        cursor.execute("SELECT * FROM CONDUCTORS JOIN RESERVES USING (CONDUCTOR_ID) JOIN VEHICLES USING (VEHICLE_ID)")
        resultats = cursor.fetchall()

    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")
    finally:
        cursor.close()
        connexio.close()

    return resultats


# DONAR D'ALTA UN NOU VEHICLE
class EstatVehicle(str, Enum):
    DISPONIBLE = "DISPONIBLE"
    OCUPAT = "OCUPAT"
    EN_TALLER = "EN TALLER"
    INACTIU = "INACTIU"

class VehicleModel(BaseModel):
    matricula: str
    marca: str
    model: str
    estat: EstatVehicle
    quilometratge: int

@app.post("/vehicles")
def registrar_vehicle(vehicle: VehicleModel):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor(dictionary=True)

        sql = "INSERT INTO VEHICLES (MATRICULA, MARCA, MODEL, ESTAT, QUILOMETRATGE) VALUES (%s, %s, %s, %s, %s)"
        valors = (vehicle.matricula.upper().strip().replace(" ", ""), vehicle.marca.title().strip(),
                  vehicle.model.title().strip(), vehicle.estat, vehicle.quilometratge)

        cursor.execute(sql, valors)
        connexio.commit()
        nou_id = cursor.lastrowid

    except mysql.connector.Error as e:
        connexio.rollback()
        if e.errno == 1062:
            raise HTTPException(status_code=409, detail="Aquesta matrícula ja existeix a la base de dades")
        else:
            raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")

    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Vehicle afegit amb ID: {nou_id}"}

# REGISTRAR UN MANTENIMENT NOU
class MantenimentModel(BaseModel):
    vehicle_id: int
    descripcio: str
    cost: float
    data_manteniment: datetime.date

@app.post("/manteniments")
def registrar_manteniment(manteniment: MantenimentModel):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor(dictionary=True)

        sql = "INSERT INTO MANTENIMENTS (VEHICLE_ID, DESCRIPCIO, COST, DATA_MANTENIMENT) VALUES (%s, %s, %s, %s)"
        valors = (manteniment.vehicle_id, manteniment.descripcio.strip(), manteniment.cost, manteniment.data_manteniment)
        cursor.execute(sql, valors)
        connexio.commit()
        nou_id = cursor.lastrowid

    except mysql.connector.Error as e:
        connexio.rollback()
        if e.errno == 1452:
            raise HTTPException(status_code=404, detail=f"El vehicle amb ID {manteniment.vehicle_id} no existeix")
        else:
            raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")
    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Manteniment afegit amb ID: {nou_id}"}

# REGISTRAR UNA NOVA RESERVA
class EstatReserva(str, Enum):
    ACTIVA = "ACTIVA"
    PENDENT = "PENDENT"
    FINALITZADA = "FINALITZADA"

class ReservaModel(BaseModel):
    vehicle_id: int
    conductor_id: int
    data_inici: datetime.datetime
    data_fi: datetime.datetime
    estat_reserva: EstatReserva

@app.post("/reserves")
def registrar_reserva(reserva: ReservaModel):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor(dictionary=True)

        sql = "INSERT INTO RESERVES (VEHICLE_ID, CONDUCTOR_ID, DATA_INICI, DATA_FI, ESTAT_RESERVA) VALUES (%s, %s, %s, %s, %s)"
        valors = (reserva.vehicle_id, reserva.conductor_id, reserva.data_inici,
                  reserva.data_fi, reserva.estat_reserva)
        cursor.execute(sql, valors)
        connexio.commit()
        nou_id = cursor.lastrowid

    except mysql.connector.Error as e:
        connexio.rollback()
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")
    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Reserva registrada amb ID: {nou_id}"}

# REGISTRAR UN NOU CONDUCTOR
class ConductorModel(BaseModel):
    nom: str
    carnet: str
    telefon: str

@app.post("/conductors")
def registrar_conductor(conductor: ConductorModel):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor(dictionary=True)

        sql = "INSERT INTO CONDUCTORS (NOM, CARNET, TELEFON) VALUES (%s, %s, %s)"
        valors = (conductor.nom, conductor.carnet, conductor.telefon)

        cursor.execute(sql, valors)
        connexio.commit()
        nou_id = cursor.lastrowid
    except mysql.connector.Error as e:
        connexio.rollback()

        if e.errno == 1062:
            raise HTTPException(status_code=409, detail="Aquest carnet o número de telèfon ja existeix a la base de dades")
        else:
            raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")

    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Conductor afegit amb ID: {nou_id}"}


# EDITAR INFORMACIÓ D'UN VEHICLE
class VehicleUpdateModel(BaseModel):
    estat: EstatVehicle
    quilometratge: int

@app.put("/vehicles/{matricula}")
def editar_dades(matricula: str, dades: VehicleUpdateModel):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor()

        sql = "UPDATE VEHICLES SET ESTAT = %s, QUILOMETRATGE = %s WHERE MATRICULA = %s"
        cursor.execute(sql,(dades.estat, dades.quilometratge,
                            matricula.upper().strip().replace(" ", "")))
        connexio.commit()

        files_modificades = cursor.rowcount

        if files_modificades == 0:
            connexio.rollback()
            raise HTTPException(status_code=404, detail="Vehicle no trobat.")

    except mysql.connector.Error as e:
        connexio.rollback()
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")

    finally:
        cursor.close()
        connexio.close()

    matricula_neta = matricula.upper().strip().replace(" ", "")
    return {"estat": "ok", "missatge": f"Vehicle amb matrícula {matricula_neta} actualitzat correctament"}

# MODIFICAR ESTAT D'UNA RESERVA
class ReservaUpdateModel(BaseModel):
    estat_reserva: EstatReserva

@app.put("/reserves/{reserva_id}")
def modificar_estat_reserva(reserva_id: int, estat_reserva: ReservaUpdateModel):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor()

        sql = "UPDATE RESERVES SET ESTAT_RESERVA = %s WHERE RESERVA_ID = %s"
        cursor.execute(sql, (estat_reserva.estat_reserva, reserva_id))
        connexio.commit()

        files_modificades = cursor.rowcount

        if files_modificades == 0:
            connexio.rollback()
            raise HTTPException(status_code=404, detail="Reserva no trobada.")

    except mysql.connector.Error as e:
        connexio.rollback()
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")

    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Reserva amb ID {reserva_id} modificada correctament"}

# MODIFICAR EL TELÈFON D'UN CONDUCTOR
class ConductorUpdateModel(BaseModel):
    telefon: str

@app.put("/conductors/{conductor_id}")
def modificar_tlf_conductor(conductor_id: int, telefon: ConductorUpdateModel):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor()

        sql = "UPDATE CONDUCTORS SET TELEFON = %s WHERE CONDUCTOR_ID = %s"
        cursor.execute(sql, (telefon.telefon, conductor_id))
        connexio.commit()

        files_modificades = cursor.rowcount

        if files_modificades == 0:
            connexio.rollback()
            raise HTTPException(status_code=404, detail="Conductor no trobat.")

    except mysql.connector.Error as e:
        connexio.rollback()
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")

    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Conductor amb ID {conductor_id} modificat correctament"}

# DONAR DE BAIXA UN VEHICLE
@app.delete("/vehicles/{matricula}")
def eliminar_vehicle(matricula: str):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor()

        cursor.execute("DELETE FROM VEHICLES WHERE MATRICULA = %s",
                       (matricula.upper().strip().replace(" ", ""),))
        connexio.commit()

        files_eliminades = cursor.rowcount

        if files_eliminades == 0:
            raise HTTPException(status_code=404, detail="Vehicle no trobat.")

    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")

    finally:
        cursor.close()
        connexio.close()

    matricula_neta = matricula.upper().strip().replace(" ", "")
    return {"estat": "ok", "missatge": f"Vehicle amb matrícula {matricula_neta} eliminat correctament"}

# ELIMINAR UNA RESERVA
@app.delete("/reserves/{reserva_id}")
def eliminar_reserva(reserva_id: int):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor()

        cursor.execute("DELETE FROM RESERVES WHERE RESERVA_ID = %s", (reserva_id,))
        connexio.commit()

        files_eliminades = cursor.rowcount

        if files_eliminades == 0:
            raise HTTPException(status_code=404, detail="Reserva no trobada.")

    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")

    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Reserva amb ID {reserva_id} eliminada correctament"}

# ELIMINAR UN CONDUCTOR
@app.delete("/conductors/{conductor_id}")
def eliminar_conductor(conductor_id: int):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor()

        cursor.execute("DELETE FROM CONDUCTORS WHERE CONDUCTOR_ID = %s", (conductor_id,))
        connexio.commit()

        files_eliminades = cursor.rowcount

        if files_eliminades == 0:
            raise HTTPException(status_code=404, detail="Conductor no trobat.")
    except mysql.connector.Error as e:
        connexio.rollback()

        if e.errno == 1451:
            raise HTTPException(status_code=409, detail="Aquest conductor té reserves i no es pot esborrar")
        else:
            raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")
    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Conductor amb ID {conductor_id} eliminat correctament"}