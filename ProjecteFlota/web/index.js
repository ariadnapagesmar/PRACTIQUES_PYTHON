const divLlistatVehicles = document.getElementById("div_llistat_vehicles")
const selectFiltreVehicles = document.getElementById("select_filtre_vehicles")

function pintarVehicles(llista) {

    let fila = ""
    let colorEstat = ""

    for (const vehicle of llista) {
        if (vehicle.ESTAT === "DISPONIBLE") {
            colorEstat = "color: green"
        } else if (vehicle.ESTAT === "OCUPAT") {
            colorEstat = "color: red"
        } else if (vehicle.ESTAT === "EN TALLER") {
            colorEstat = "color: orange"
        }

        if (selectFiltreVehicles.value === "Tots" || selectFiltreVehicles.value === vehicle.ESTAT) {

            if (idEditarVehicle === vehicle.VEHICLE_ID) {
                fila += `<div class="targeta">
                <p><strong>Matrícula: </strong>${vehicle.MATRICULA}</p>
                <p><strong>Marca: </strong>${vehicle.MARCA}</p>
                <p><strong>Model: </strong>${vehicle.MODEL}</p>
                <p style="${colorEstat}"><strong>Estat: </strong><select name="select_editar_estat" id="select_editar_estat">
                    <option value="DISPONIBLE">Disponible</option>
                    <option value="OCUPAT">Ocupat</option>
                    <option value="EN TALLER">En taller</option>
                </select></p>
                <p><strong>Quilometratge: </strong><input type="number" id="input_editar_quilometratge" value="${vehicle.QUILOMETRATGE}"></p>
                <button onclick="guardarDadesVehicle(${vehicle.VEHICLE_ID})">Guardar</button>
                <button onclick="eliminarVehicle(${vehicle.VEHICLE_ID})">Eliminar</button>
                </div>`
            } else {
                fila += `<div class="targeta">
                <p><strong>Matrícula: </strong>${vehicle.MATRICULA}</p>
                <p><strong>Marca: </strong>${vehicle.MARCA}</p>
                <p><strong>Model: </strong>${vehicle.MODEL}</p>
                <p style="${colorEstat}"><strong>Estat: </strong>${vehicle.ESTAT}</p>
                <p><strong>Quilometratge: </strong>${vehicle.QUILOMETRATGE} km</p>
                <button onclick="modificarDadesVehicle(${vehicle.VEHICLE_ID})">Editar</button>
                <button onclick="eliminarVehicle(${vehicle.VEHICLE_ID})">Eliminar</button>
                </div>`
            }
        }
    }

    divLlistatVehicles.innerHTML = fila
}

let pErrorLlistatVehicles = document.getElementById("p_error_llistat")
let vehiclesGuardats = []

async function carregarVehicles() {

    try {
        const resposta = await fetch("http://127.0.0.1:8000/vehicles")
        const dadesVehicles = await resposta.json()

        vehiclesGuardats = dadesVehicles
        aplicarFiltresVehicles()
    } catch (error) {
        pErrorLlistatVehicles.innerHTML = "No s'ha pogut connectar amb el servidor.<br>" + error
    }
}

carregarVehicles()
selectFiltreVehicles.addEventListener("change", aplicarFiltresVehicles)

let pErrorFormulari = document.getElementById("p_error_formulari")

async function registrarVehicle() {

    const inputMatricula = document.getElementById("input_matricula")
    const inputMarca = document.getElementById("input_marca")
    const inputModel = document.getElementById("input_model")
    const selectEstat = document.getElementById("select_estat")
    const inputQuilometratge = document.getElementById("input_quilometratge")

    const matriculaNova = inputMatricula.value.trim()
    const marcaNova = inputMarca.value.trim()
    const modelNou = inputModel.value.trim()
    const estatNou = selectEstat.value.trim()
    const quilometratgeNou = inputQuilometratge.value.trim()

    const nouVehicle = {
        matricula: matriculaNova,
        marca: marcaNova,
        model: modelNou,
        estat: estatNou,
        quilometratge: Number(quilometratgeNou)
    }

    if (matriculaNova === "" || marcaNova === "" || modelNou === "" ||
        estatNou === "" || quilometratgeNou === "") {
        pErrorFormulari.innerHTML = "Les dades no són correctes"
        return
    } else {
        const resposta = await fetch("http://127.0.0.1:8000/vehicles", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(nouVehicle)
        })

        if (!resposta.ok) {
            const error = await resposta.json()
            pErrorFormulari.innerHTML = error.detail
        } else {
            const dades = await resposta.json()
            pErrorFormulari.innerHTML = dades.missatge
            inputMatricula.value = ""
            inputMarca.value = ""
            inputModel.value = ""
            selectEstat.value = ""
            inputQuilometratge.value = ""
        }
    }

    carregarVehicles()
    omplirSelectReserves()
}

const btnRegistrarVehicle = document.getElementById("btn_registrar_vehicle")
btnRegistrarVehicle.addEventListener("click", registrarVehicle)

async function eliminarVehicle(vehicle_id) {

    if (!confirm("Segur que vols eliminar aquest vehicle?")) {
        return
    }

    const pErrorEliminarVehicle = document.getElementById("p_error_eliminar_vehicle")
    const resposta = await fetch(`http://127.0.0.1:8000/vehicles/${vehicle_id}`, {
        method: "DELETE",
    })

    const dades = await resposta.json()

    if (!resposta.ok) {
        pErrorEliminarVehicle.innerHTML = dades.detail
    } else {
        console.log(dades.missatge)
        pErrorEliminarVehicle.innerHTML = dades.missatge
        await carregarVehicles()
    }
}

let idEditarVehicle = ""

async function modificarDadesVehicle(vehicle_id) {

    idEditarVehicle = vehicle_id
    aplicarFiltresVehicles(vehiclesGuardats)
}

async function guardarDadesVehicle(vehicle_id) {

    const novesDades = {
        estat: document.getElementById("select_editar_estat").value,
        quilometratge: Number(document.getElementById("input_editar_quilometratge").value)
    }

    const resposta = await fetch(`http://127.0.0.1:8000/vehicles/${vehicle_id}`, {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(novesDades)
    })

    const dades = await resposta.json()
    const pErrorEditarVehicle = document.getElementById("p_error_eliminar_vehicle")

    if (!resposta.ok) {
        pErrorEditarVehicle.innerHTML = "Error: " + dades.detail
    } else {
        pErrorEditarVehicle.innerHTML = dades.missatge
        idEditarVehicle = ""
        await carregarVehicles()
    }
}

const inputCercadorVehicles = document.getElementById("input_cercador_vehicles")
function aplicarFiltresVehicles() {

    const vehiclesFiltrats = []

    for (const vehicle of vehiclesGuardats) {
        if (inputCercadorVehicles.value === "" || vehicle.MATRICULA.toLowerCase().includes(inputCercadorVehicles.value.toLowerCase())) {
            vehiclesFiltrats.push(vehicle)
        }
    }

    vehiclesFiltrats.sort((a, b) => a.MATRICULA.localeCompare(b.MATRICULA))

    pintarVehicles(vehiclesFiltrats)
}
inputCercadorVehicles.addEventListener("input", aplicarFiltresVehicles)

function formatarData(data) {
    return new Date(data).toLocaleDateString('ca-ES', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    })
}

const tbodyReserves = document.getElementById("tbody_reserves")
let reservesGuardades = []
const selectFiltreReserves = document.getElementById("select_filtre_reserves")

function pintarReserves(dades) {

    let fila = ""
    let color = "black"

    for (const reserva of dades) {
        if (reserva.ESTAT_RESERVA === "ACTIVA") {
            color = "green"
        } else if (reserva.ESTAT_RESERVA === "FINALITZADA") {
            color = "gray"
        } else if (reserva.ESTAT_RESERVA === "PENDENT") {
            color = "orange"
        }

        if (selectFiltreReserves.value === "Totes" || selectFiltreReserves.value === reserva.ESTAT_RESERVA) {
            if (idEditarReserva === reserva.RESERVA_ID) {
                fila += `<tr>
                <td>${reserva.MATRICULA}</td>
                <td>${reserva.NOM}</td>
                <td>${formatarData(reserva.DATA_INICI)}</td>
                <td>${formatarData(reserva.DATA_FI)}</td>
                <td><select name="select_modificar_reserva" id="select_modificar_reserva">
                    <option value="ACTIVA">Activa</option>
                    <option value="PENDENT">Pendent</option>
                    <option value="FINALITZADA">Finalitzada</option>
                </select></td>
                <td><button onclick="guardarEstatReserva(${reserva.RESERVA_ID})">Guardar</button></td>
                <td><button onclick="eliminarReserva(${reserva.RESERVA_ID})">Esborrar</button></td>
                </tr>`
            } else {
                fila += `<tr>
                <td>${reserva.MATRICULA}</td>
                <td>${reserva.NOM}</td>
                <td>${formatarData(reserva.DATA_INICI)}</td>
                <td>${formatarData(reserva.DATA_FI)}</td>
                <td style="color: ${color}">${reserva.ESTAT_RESERVA}</td>
                <td><button onclick="modificarEstatReserva(${reserva.RESERVA_ID})">Editar</button></td>
                <td><button onclick="eliminarReserva(${reserva.RESERVA_ID})">Esborrar</button></td>
                </tr>`
            }
        }
    }
    tbodyReserves.innerHTML = fila
}

let pErrorTaulaReserves = document.getElementById("p_error_taula_reserves")

async function carregarReserves() {

    try {
        const resposta = await fetch(`http://127.0.0.1:8000/reserves`)
        const dadesReserves = await resposta.json()

        reservesGuardades = dadesReserves
        aplicarFiltresReserves()

    } catch (error) {
        pErrorTaulaReserves.innerHTML = "No s'ha pogut connectar amb el servidor.<br>" + error
    }
}

carregarReserves()
selectFiltreReserves.addEventListener("change", aplicarFiltresReserves)

async function omplirSelectReserves() {

    const respostaVehicles = await fetch(`http://127.0.0.1:8000/vehicles`)
    const respostaConductors = await fetch(`http://127.0.0.1:8000/conductors`)
    const llistaVehicles = await respostaVehicles.json()
    const llistaConductors = await respostaConductors.json()

    const selectVehicle = document.getElementById("select_vehicle")
    const selectConductor = document.getElementById("select_conductor")

    let optionVehicle = ""
    let optionConductor = ""

    for (const vehicle of llistaVehicles) {
        optionVehicle += `<option value="${vehicle.VEHICLE_ID}">${vehicle.MATRICULA}</option>`
    }

    for (const conductor of llistaConductors) {
        optionConductor += `<option value="${conductor.CONDUCTOR_ID}">${conductor.NOM}</option>`
    }

    selectVehicle.innerHTML = optionVehicle
    selectConductor.innerHTML = optionConductor

}

omplirSelectReserves()

let pErrorFormulariReserves = document.getElementById("p_error_formulari_reserves")

async function registrarReserva() {

    const selectVehicle = document.getElementById("select_vehicle")
    const selectConductor = document.getElementById("select_conductor")
    const inputDataInici = document.getElementById("input_data_inici")
    const inputDataFi = document.getElementById("input_data_fi")
    const selectEstatReserva = document.getElementById("select_estat_reserva")

    const vehicleId = selectVehicle.value
    const conductorId = selectConductor.value
    const dataInici = inputDataInici.value
    const dataFi = inputDataFi.value
    const estatReserva = selectEstatReserva.value

    const novaReserva = {
        vehicle_id: Number(vehicleId),
        conductor_id: Number(conductorId),
        data_inici: dataInici,
        data_fi: dataFi,
        estat_reserva: estatReserva
    }

    if (dataFi < dataInici || vehicleId === "" || conductorId === "" || dataInici === ""
        || dataFi === "" || estatReserva === "") {
        pErrorFormulariReserves.innerHTML = "Les dades no són vàlides. Torna-ho a intentar."
        return

    } else {
        const resposta = await fetch("http://127.0.0.1:8000/reserves", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(novaReserva)
        })

        if (!resposta.ok) {
            const error = await resposta.json()
            pErrorFormulariReserves.innerHTML = error.detail
        } else {
            const dades = await resposta.json()
            pErrorFormulariReserves.innerHTML = dades.missatge
            inputDataInici.value = ""
            inputDataFi.value = ""
            selectEstatReserva.value = ""
        }
    }

    carregarReserves()

}

const btnReservar = document.getElementById("btn_reservar")
btnReservar.addEventListener("click", registrarReserva)

async function eliminarReserva(reserva_id) {

    if (!confirm("Segur que vols esborrar aquesta reserva?")) {
        return
    }

    const resposta = await fetch(`http://127.0.0.1:8000/reserves/${reserva_id}`, {
        method: "DELETE",
    })

    const dades = await resposta.json()

    if (!resposta.ok) {
        pErrorTaulaReserves.innerHTML = dades.detail
    } else {
        pErrorTaulaReserves.innerHTML = dades.missatge
        await carregarReserves()
    }

}

let idEditarReserva = ""
async function modificarEstatReserva(reserva_id) {

    idEditarReserva = reserva_id
    aplicarFiltresReserves(reservesGuardades)

}

async function guardarEstatReserva(reserva_id) {
    
    const reservaModificada = {
        estat_reserva: document.getElementById("select_modificar_reserva").value
    }

    const resposta = await fetch(`http://127.0.0.1:8000/reserves/${reserva_id}`, {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(reservaModificada)
    })

    const dades = await resposta.json()

    if (!resposta.ok) {
        pErrorTaulaReserves.innerHTML = "Error: " + dades.detail
    } else {
        pErrorTaulaReserves.innerHTML = dades.missatge
        idEditarReserva = ""
        await carregarReserves()
    }
}

const inputCercadorReserves = document.getElementById("input_cercador_reserves")
function aplicarFiltresReserves() {

    const reservesFiltrades = []

    for (const reserva of reservesGuardades) {
        if (inputCercadorReserves.value === "" || reserva.MATRICULA.toLowerCase().includes(inputCercadorReserves.value.toLowerCase())) {
            reservesFiltrades.push(reserva)
        }
    }

    reservesFiltrades.sort((a, b) => a.MATRICULA.localeCompare(b.MATRICULA))

    pintarReserves(reservesFiltrades)
}
inputCercadorReserves.addEventListener("input", aplicarFiltresReserves)

function refrescar() {
    // 1. si idEditar no és null O idEditarReserva no és "", fes return
    if (idEditarVehicle !== "" || idEditarReserva !== "") {
        return
    }

    carregarVehicles()
    carregarReserves()
    // 2. si no, crida carregarVehicles() i carregarReserves()
}
// 3. i a sota: setInterval(refrescar, 10000)
setInterval(refrescar, 10000)


