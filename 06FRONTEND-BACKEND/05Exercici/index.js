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

        if (comptadorConductorsRepetits[conductor.NOM] > 1) {
            fila += `<div class="targeta">
            <p style="color: red"><strong>Nom: </strong>${conductor.NOM}</p>
            <p><strong>Carnet: </strong>${conductor.CARNET}</p>
            <p><strong>Telèfon: </strong>${conductor.TELEFON}</p>
            </div>`
        } else {
            fila += `<div class="targeta">
            <p><strong>Nom: </strong>${conductor.NOM}</p>
            <p><strong>Carnet: </strong>${conductor.CARNET}</p>
            <p><strong>Telèfon: </strong>${conductor.TELEFON}</p>
            </div>`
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

async function registrarConductors() {

    const inputNom = document.getElementById("input_nom")
    const inputCarnet = document.getElementById("input_carnet")
    const inputTelefon = document.getElementById("input_telefon")

    const nomNou = inputNom.value
    const carnetNou = inputCarnet.value
    const telefonNou = inputTelefon.value

    const nouConductor = {
        nom: nomNou,
        carnet: carnetNou,
        telefon: telefonNou
    }

    if ((inputNom.value.trim() === "" || inputCarnet.value.trim() === "" || inputTelefon.value.trim() === "") ||
        (inputCarnet.value.length !== 9 || !/^\d{9}$/.test(inputTelefon.value))) {

        pMissatgeErrorFormulari.innerHTML = "El número de telèfon o el carnet no són correctes."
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

