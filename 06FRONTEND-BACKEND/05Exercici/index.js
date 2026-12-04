// Bloc 2: Afegir i validar (4-6)

// 4. Formulari d'alta
//  Fes un formulari amb tres <input type="text"> (nom, carnet, telèfon) i un botó
//  "Afegir" que faci el POST.
//  👉 Backend: POST /conductors amb un model Pydantic. El carnet i el telèfon són
//  UNIQUE a la BD, així que el 1062 s'ha de convertir en un 409 amb un missatge clar,
//  com ho vas fer amb la matrícula.

// 5. Validar abans d'enviar
//  Abans del fetch, comprova que cap camp estigui buit (després de .trim()), que el
//  telèfon tingui exactament 9 xifres i que el carnet tingui 9 caràcters. Si alguna
//  cosa falla, mostra el missatge i fes return.
//  👉 🆕 Compte amb una cosa: el valor d'un <input> buit no és null, és "". Pensa com
//  ho has de comparar.
//  👉 Repte opcional: investiga què és una expressió regular (/^\d{9}$/.test(text))
//  i prova-la al telèfon.

// 6. Un error per camp
//  En lloc d'un sol missatge, posa un <span> d'error sota cada input i mostra només
//  l'error del camp que falla. Quan tot va bé, esborra els errors, buida el formulari i
//  repinta les targetes.
//  👉 🆕 Fes una funció netejarErrors() que buidi tots els <span> al començament de
//  cada validació.

// Bloc 3: Esborrar, editar i filtrar (7-9)

// 7. Botó "Esborrar" a cada targeta
//  Afegeix un botó que esborri el conductor, amb confirm(...) abans.
//  👉 Backend: DELETE /conductors/{conductor_id}.
//  👉 🆕 Prova d'esborrar un conductor que tingui reserves (per exemple el 1). MariaDB
//  donarà l'error 1451 (clau forana). Converteix-lo en un 409 amb "Aquest conductor
//  té reserves i no es pot esborrar", i que el missatge surti a la pàgina.
//  👉 Pensa bé l'ordre: la pregunta de confirm ha d'anar abans del fetch.

// 8. Editar el telèfon a la mateixa targeta
//  Afegeix un botó "Editar" que canviï el telèfon de la targeta per un <input> i el
//  botó per "Guardar". En guardar, fa el PUT i repinta.
//  👉 Backend: PUT /conductors/{conductor_id} que actualitzi el telèfon (model Pydantic
//  amb només el telèfon).
//  👉 🆕 Necessites saber quina targeta s'està editant. Guarda-ho en una variable
//  fora de la funció, per exemple let idEditant = null, i dins del bucle de pintar
//  fes un if (conductor.CONDUCTOR_ID === idEditant). Segur que et recorda al que
//  vas fer amb l'estat "editant" a la FitnessApp.

// 9. Cercador en viu que no es perd
//  Afegeix un <input> que filtri per nom mentre escrius. Ha de seguir funcionant
//  després d'afegir, editar o esborrar (si hi ha text escrit, la llista repintada ha
//  de continuar filtrada).
//  👉 🆕 Fes una sola funció aplicarFiltres() que llegeixi el valor de l'input i les
//  dades guardades, filtri i cridi pintarConductors. Totes les altres funcions, quan
//  acabin, criden aquesta en lloc de pintar directament.

const divGranConductors = document.getElementById("div_gran_conductors")
let pMissatgeErrorDiv = document.getElementById("p_missatge_error_div")

const pComptadorConductors = document.getElementById("p_comptador_conductors")

function pintarConductors(llista) {

    let fila = ""
    let comptadorConductors = 0
    const comptadorConductorsRepetits = {}

    for (const conductor of llista) {
        comptadorConductorsRepetits[conductor.NOM] = (comptadorConductorsRepetits[conductor.NOM] || 0) + 1
    }

    for (const conductor of llista) {

        if (idEditar === conductor.CONDUCTOR_ID) {
            fila += `<div class="targeta">
                <p><strong>Nom: </strong>${conductor.NOM}</p>
                <p><strong>Carnet: </strong>${conductor.CARNET}</p>
                <p><strong>Telèfon: </strong><input type="text" id="input_tlf" value="${conductor.TELEFON}"></p>
                <button onclick="guardarTelefon(${conductor.CONDUCTOR_ID})">Guardar</button>
                <button onclick="eliminarConductor(${conductor.CONDUCTOR_ID})">Eliminar</button>
                </div>`
        } else {

            if (comptadorConductorsRepetits[conductor.NOM] > 1) {
                fila += `<div class="targeta">
                <p style="color: red"><strong>Nom: </strong>${conductor.NOM}</p>
                <p><strong>Carnet: </strong>${conductor.CARNET}</p>
                <p><strong>Telèfon: </strong>${conductor.TELEFON}</p>
                <button onclick="modificarTlfConductor(${conductor.CONDUCTOR_ID})">Editar</button>
                <button onclick="eliminarConductor(${conductor.CONDUCTOR_ID})">Eliminar</button>
                </div>`
            } else {
                fila += `<div class="targeta">
                <p><strong>Nom: </strong>${conductor.NOM}</p>
                <p><strong>Carnet: </strong>${conductor.CARNET}</p>
                <p><strong>Telèfon: </strong>${conductor.TELEFON}</p>
                <button onclick="modificarTlfConductor(${conductor.CONDUCTOR_ID})">Editar</button>
                <button onclick="eliminarConductor(${conductor.CONDUCTOR_ID})">Eliminar</button>
                </div>`
            }
        }
        comptadorConductors += 1
    }

    divGranConductors.innerHTML = fila
    pComptadorConductors.innerHTML = "Hi ha " + comptadorConductors + " conductors."
}

const btnOrdenarConductors = document.getElementById("btn_ordenar_conductors")
btnOrdenarConductors.addEventListener("click", () => {
    const conductorsOrdenats = conductorsGuardats.sort((a, b) => a.NOM.localeCompare(b.NOM))

    pintarConductors(conductorsOrdenats)
})

let idEditar = null

async function modificarTlfConductor(conductor_id) {
    idEditar = conductor_id
    pintarConductors(conductorsGuardats)

}

let pErrorModificar = document.getElementById("p_error_modificar")

async function guardarTelefon(conductor_id) {

    const nouTelefon = {
        telefon: document.getElementById("input_tlf").value
    }

    const resposta = await fetch(`http://127.0.0.1:8000/conductors/${conductor_id}`,{
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(nouTelefon)
    })

    const dades = await resposta.json()

    if (!resposta.ok) {
        pErrorModificar.innerText = "Error: " + dades.detail
    } else {
        pErrorModificar.innerText = dades.missatge
        idEditar = null
        await carregarConductors()
    }

}

let pErrorEliminar = document.getElementById("p_error_eliminar")

async function eliminarConductor(conductor_id) {

    if (!confirm("Segur que vols esborrar el conductor amb ID " + conductor_id + "?")) {
        return
    }

    const resposta = await fetch(`http://127.0.0.1:8000/conductors/${conductor_id}`, {
        method: "DELETE"
    })

    if (!resposta.ok) {
        const error = await resposta.json()
        pErrorEliminar.innerHTML = error.detail
    } else {
        const dades = await resposta.json()
        pErrorEliminar.innerHTML = dades.missatge
        await carregarConductors()
    }
}

let conductorsGuardats = []

async function carregarConductors() {

    try {
        const resposta = await fetch("http://127.0.0.1:8000/conductors")
        const dadesConductors = await resposta.json()

        pintarConductors(dadesConductors)
        conductorsGuardats = dadesConductors

    } catch (error) {
        pMissatgeErrorDiv.innerHTML = "No s'ha pogut connectar amb el servidor.<br>" + error
    }
}

carregarConductors()

const btnRegistrar = document.getElementById("btn_registrar")
btnRegistrar.addEventListener("click", (registrarConductors))

let pMissatgeErrorFormulari = document.getElementById("p_missatge_error_formulari")
let spanNom = document.getElementById("span_error_nom")
let spanCarnet = document.getElementById("span_error_carnet")
let spanTelefon = document.getElementById("span_error_telefon")


function netejarErrors() {
    spanNom.innerHTML = ""
    spanCarnet.innerHTML = ""
    spanTelefon.innerHTML = ""
}

async function registrarConductors() {

    netejarErrors()

    const inputNom = document.getElementById("input_nom")
    const inputCarnet = document.getElementById("input_carnet")
    const inputTelefon = document.getElementById("input_telefon")

    const nomNou = inputNom.value.trim()
    const carnetNou = inputCarnet.value.trim()
    const telefonNou = inputTelefon.value.trim()

    const nouConductor = {
        nom: nomNou,
        carnet: carnetNou,
        telefon: telefonNou
    }

    if (inputNom.value === "") {
        spanNom.innerHTML = "No pots deixar el camp del nom buit."
        return
    } else if (inputCarnet.value === "" || inputCarnet.value.length !== 9) {
        spanCarnet.innerHTML = "Aquest carnet de conduir no és vàlid."
        return
    } else if (inputTelefon.value === "" || !/^\d{9}$/.test(inputTelefon.value)) {
        spanTelefon.innerHTML = "Aquest número de telèfon no és vàlid."
        return
    } else {
        const resposta = await fetch("http://127.0.0.1:8000/conductors", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(nouConductor)
        })

        if (!resposta.ok) {
            const error = await resposta.json()
            pMissatgeErrorFormulari.innerHTML = error.detail
        } else {
            const dadesConductor = await resposta.json()
            pMissatgeErrorFormulari.innerHTML = dadesConductor.missatge
            inputNom.value = ""
            inputCarnet.value = ""
            inputTelefon.value = ""
        }
    }

    carregarConductors()
}

