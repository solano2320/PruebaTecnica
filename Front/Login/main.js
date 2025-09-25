const url = 'http://127.0.0.1:8000/'
const form = document.getElementById('form')

form.addEventListener('submit',async (event) => {
    event.preventDefault()

    const Form = new FormData(form);
    const data = Object.fromEntries(Form.entries());


    const Response = await fetch(`${url}Registro/Login`,{
        method:'POST',
        headers:{
            'Content-Type':'application/json'
        },
        body:JSON.stringify(data)
    })

    if(!Response.ok){
        alert('No coincide la contraseña o el usuario')
    }else{

        const respuesta = await Response.json()
        localStorage.setItem('Token',respuesta.Token)
        window.location.href = '../PaginaPrincipal/index.html'
    }
})