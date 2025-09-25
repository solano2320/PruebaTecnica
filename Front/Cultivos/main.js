const url = 'http://127.0.0.1:8000/'

async function VerCultivos() {

    const response = await fetch(`${url}Cultivos/VerCultivos`,{
        method:'GET',
        headers:{
            'Content-Type':'application/json',
        }
    })

    if(!response.ok){
        alert('Error')
    }else{
        const Lista = document.getElementById('ul')
        const respuesta = await response.json()

        Lista.innerHTML="";
        respuesta.Usuarios.forEach(element => {
            const ul = document.createElement('ul')
            ul.textContent=(`El cultivo en la fecha ${element.Fecha} en ${element.Ubicacion}`)
            Lista.appendChild(ul)
        });

    }
}

async function VerCultivo() {
    const ID = document.getElementById('CultivoId').value;

    const response = await fetch(`${url}Cultivos/VerIndividual/${ID}`,{
        method:'GET',
        headers:{
            'Content-Type':'application/json',
        }
    })

    if(!response.ok){
        alert('Error')
    }else{
        
        const Lista = document.getElementById('ListaCultivos')
        const respuesta = await response.json()
        Lista.innerHTML=""

        Lista.innerHTML = `Cultivo con fecha ${respuesta.usuario.Fecha} en ${respuesta.usuario.Ubicacion}`
       

    }
}


async function Eliminar() {
    const ID = document.getElementById('CultivoId').value;

    const response = await fetch(`${url}Cultivos/Eliminar/${ID}`,{
        method:'DELETE',
        headers:{
            'Content-Type':'application/json',
        }
    })

    if(!response.ok){
        alert('Error')
    }else{
        const Lista = document.getElementById('ListaCultivos')
        const respuesta = await response.json()

        Lista.innerHTML = 'Se elimino'

    }
}


const form = document.getElementById('form')

form.addEventListener('submit',async (event) => {
    event.preventDefault()

    const Form = new FormData(form);
    const data = Object.fromEntries(Form.entries());


    const Response = await fetch(`${url}Cultivos/Add`,{
        method:'POST',
        headers:{
            'Content-Type':'application/json'
        },
        body:JSON.stringify(data)
    })

    if(!Response.ok){
        alert('Error')
    }else{

        const respuesta = await Response.json()
        alert(`Se agrego el cultivo con fecha ${respuesta.Mensaje.Fecha}`)
    }
})