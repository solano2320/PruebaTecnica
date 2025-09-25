const url = 'http://127.0.0.1:8000/'
const token = localStorage.getItem('Token')

async function VerNombre() {

    const response = await fetch(`${url}Registro/Verusuario`,{
        method:'GET',
        headers:{
            'Content-Type':'application/json',
            'Authorization':`Token ${token}`
        }
    })

    if(!response.ok){
        alert('Error')
    }else{
        const Nombre = document.getElementById('p')
        const respuesta = await response.json()

        Nombre.innerHTML = `Bienvenido ${respuesta.Usuario}`

    }
}
VerNombre()

async function VerColaboradores() {

    const response = await fetch(`${url}Colaboradores/VerColaboradores`,{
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
            ul.textContent=(`Señor ${element.Nombre} en el cargo ${element.Cargo}`)
            Lista.appendChild(ul)
        });

    }
}

async function VerColaborador() {
    const ID = document.getElementById('ColaboradorID').value;

    const response = await fetch(`${url}Colaboradores/VerColaborador/${ID}`,{
        method:'GET',
        headers:{
            'Content-Type':'application/json',
        }
    })

    if(!response.ok){
        alert('Error')
    }else{
        
        const Lista = document.getElementById('listaColaborador')
        const respuesta = await response.json()
        Lista.innerHTML=""

        Lista.innerHTML = `Señor ${respuesta.usuario.Nombre} en el cargo ${respuesta.usuario.Cargo}`
       

    }
}

async function Herramienta() {
    
    window.location.href = '../AgregarMaquina/index.html'
}
async function Cultivos() {
    
    window.location.href = '../Cultivos/index.html'
}
async function Eliminar() {
    const ID = document.getElementById('ColaboradorID').value;

    const response = await fetch(`${url}Colaboradores/Eliminar/${ID}`,{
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


    const Response = await fetch(`${url}Colaboradores/Add`,{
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
        alert(`Se agrego a ${respuesta.Mensaje.Nombre}`)
    }
})