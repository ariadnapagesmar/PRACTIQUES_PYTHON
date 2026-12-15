const divLlistatVehicles = document.getElementById("div_llistat_vehicles")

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

        if (idEditar === vehicle.VEHICLE_ID) {
            fila += `<div class="targeta">
            <p><strong>Matrícula: </strong>${vehicle.MATRICULA}</p>
            <p><strong>Marca: </strong>${vehicle.MARCA}</p>
            <p><strong>Model: </strong>${vehicle.MODEL}</p>
            <p style="${colorEstat}"><strong>Estat: </strong><select name="select_editar_estat" id="select_editar_estat">
                <option value=""></option>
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

    divLlistatVehicles.innerHTML = fila
}

let pErrorLlistatVehicles = document.getElementById("p_error_llistat")
let vehiclesGuardats = []

async function carregarVehicles() {

    try {
        const resposta = await fetch("http://127.0.0.1:8000/vehicles")
        const dadesVehicles = await resposta.json()

        pintarVehicles(dadesVehicles)
        vehiclesGuardats = dadesVehicles
    } catch (error) {
        pErrorLlistatVehicles.innerHTML = "No s'ha pogut connectar amb el servidor.<br>" + error
    }
}

carregarVehicles()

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
        pErrorEliminarVehicle.innerHTML = ""
        await carregarVehicles()
    }
}

let idEditar = null

async function modificarDadesVehicle(vehicle_id) {

    idEditar = vehicle_id
    pintarVehicles(vehiclesGuardats)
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
        idEditar = null
        await carregarVehicles()
    }
}
