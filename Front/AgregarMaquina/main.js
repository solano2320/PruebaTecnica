const url = 'http://127.0.0.1:8000/'

async function VerMaquinarias() {

    const response = await fetch(`${url}Maquinaria/VerMaquinaria`,{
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
            ul.textContent=(`La maquina ${element.Referencia} en estado ${element.Estado}`)
            Lista.appendChild(ul)
        });

    }
}

async function VerMaquinaria() {
    const ID = document.getElementById('MaquinariaID').value;

    const response = await fetch(`${url}Maquinaria/VerIndividual/${ID}`, {
        method:'GET',
        headers:{
            'Content-Type':'application/json',
        }
    })

    if(!response.ok){
        alert('Error')
    }else{
        const Lista = document.getElementById('ListaMaquinaria')
        const respuesta = await response.json()
        Lista.innerHTML = `maquina ${respuesta.usuario.Referencia} en estado ${respuesta.usuario.Estado}`
    }
}


async function Eliminar() {
    const ID = document.getElementById('MaquinariaID').value;

    const response = await fetch(`${url}Maquinaria/Eliminar/${ID}`,{
        method:'DELETE',
        headers:{
            'Content-Type':'application/json',
        }
    })

    if(!response.ok){
        alert('Error')
    }else{
        const Lista = document.getElementById('listaColaborador')
        const respuesta = await response.json()

        Lista.innerHTML = 'Se elimino'

    }
}


const form = document.getElementById('form')

form.addEventListener('submit',async (event) => {
    event.preventDefault()

    const Form = new FormData(form);
    const data = Object.fromEntries(Form.entries());


    const Response = await fetch(`${url}Maquinaria/Add`,{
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
        alert(`Se agrego a ${respuesta.Mensaje.Referencia}`)
    }
})