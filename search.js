const searchInput=document.getElementById('searchInput')
const searchBtn=document.getElementById('searchBtn')
const typeBtns=document.querySelectorAll('.type-btn')
let tipoAtual="email"


const listaContatos = [
  { nome: "Ana Silva", email: "ana.silva@email.com", phone: "11999998888" },
  { nome: "Bruno Costa", email: "bruno.costa@email.com", phone: "21988887777" },
  { nome: "Carlos Souza", email: "carlos.souza@email.com", phone: "31977776666" }
];

typeBtns.forEach(button=>{
button.addEventListener('click', ()=>{


    typeBtns.forEach(btn=>{
btn.classList.remove('active');
    });

button.classList.add('active');
tipoAtual=button.getAttribute('data-type')
if(tipoAtual==='email'){
    console.log('email')

}else{
    console.log('telefone')

}

});
})

function buscarcontato(){
const termobusca=searchInput.value;
console.log(termobusca)
fetch("http://127.0.0.1:5000/buscar",{
    method:"POST",
    headers:{
        "Content-Type":"application/json"
    },
body:JSON.stringify({

 "termo":termobusca, 
 "tipo":tipoAtual
})
})
}

searchBtn.addEventListener('click',buscarcontato);

searchInput.addEventListener('keydown',(event)=>{

if(event.key==='Enter'){
    buscarcontato();
}

});