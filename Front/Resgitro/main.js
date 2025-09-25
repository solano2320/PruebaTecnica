const url = 'http://127.0.0.1:8000/'
const form = document.getElementById('form')

form.addEventListener('submit',async (event) => {
    event.preventDefault()

    const Form = new FormData(form);
    const data = Object.fromEntries(Form.entries());


    const Response = await fetch(`${url}Registro/SignUp`,{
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
        window.location.href = '../Login/index.html'
    }
})