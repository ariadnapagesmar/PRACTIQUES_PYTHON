import datetime

from fastapi import FastAPI, HTTPException
import mysql.connector
from pydantic import BaseModel
from enum import Enum
from fastapi.middleware.cors import CORSMiddleware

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
        database="flota_empresa_bd",
        client_flags = [mysql.connector.ClientFlag.FOUND_ROWS]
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

# LLISTAR RESERVES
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

# REGISTRAR NOVA RESERVA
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
        valors = (reserva.vehicle_id, reserva.conductor_id, reserva.data_inici, reserva.data_fi, reserva.estat_reserva)
        cursor.execute(sql, valors)
        connexio.commit()
        nou_id = cursor.lastrowid

    except mysql.connector.Error as e:
        connexio.rollback()
        raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")

    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Reserva afegida amb ID: {nou_id}"}

# EDITAR INFORMACIÓ D'UN VEHICLE
class VehicleUpdateModel(BaseModel):
    estat: EstatVehicle
    quilometratge: int

@app.put("/vehicles/{vehicle_id}")
def editar_dades(vehicle_id: int, dades: VehicleUpdateModel):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor()

        sql = "UPDATE VEHICLES SET ESTAT = %s, QUILOMETRATGE = %s WHERE VEHICLE_ID = %s"
        cursor.execute(sql,(dades.estat, dades.quilometratge, vehicle_id,))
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

    return {"estat": "ok", "missatge": f"Vehicle amb ID {vehicle_id} actualitzat correctament"}

# MODIFICAR ESTAT RESERVA
class ReservaUpdateModel(BaseModel):
    estat_reserva: EstatReserva

@app.put("/reserves/{reserva_id}")
def modificar_estat_reserva(reserva_id: int, reserva: ReservaUpdateModel):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor()

        sql = "UPDATE RESERVES SET ESTAT_RESERVA = %s WHERE RESERVA_ID = %s"
        cursor.execute(sql, (reserva.estat_reserva, reserva_id))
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

    return {"estat": "ok", "missatge": f"Reserva amb ID {reserva_id} actualitzada amb èxit."}

# DONAR DE BAIXA UN VEHICLE
@app.delete("/vehicles/{vehicle_id}")
def eliminar_vehicle(vehicle_id: int):
    connexio = None
    cursor = None

    try:
        connexio = connectar_bd()
        cursor = connexio.cursor()

        cursor.execute("DELETE FROM VEHICLES WHERE VEHICLE_ID = %s", (vehicle_id,))
        connexio.commit()

        files_eliminades = cursor.rowcount

        if files_eliminades == 0:
            raise HTTPException(status_code=404, detail="Vehicle no trobat.")

    except mysql.connector.Error as e:
        connexio.rollback()

        if e.errno == 1451:
            raise HTTPException(status_code=409, detail="Aquest vehicle té reserves i no es pot esborrar")
        else:
            raise HTTPException(status_code=500, detail=f"Error de servidor: {e}")

    finally:
        cursor.close()
        connexio.close()

    return {"estat": "ok", "missatge": f"Vehicle amb ID {vehicle_id} eliminat correctament"}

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