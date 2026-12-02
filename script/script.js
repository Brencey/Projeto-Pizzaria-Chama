
// Consultar os dados através do ID

const campoId = document.getElementById("codigo");
const formulario = document.getElementById("formConsulta");

async function consultar_id(event) {

    event.preventDefault();

    const id = campoId.value;

    try {

        const res = await fetch("/codigo.html", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                id: id
            })
        });

        const dados = await res.json();

        const cardPedindoCodigo = document.querySelector(".consultar_card");
        const cardPedidos = document.querySelector(".pedido_card");
        const cardErro = document.querySelector(".erro_card");

        // Caso o ID não exista
        if (dados.erro) {

            cardPedindoCodigo.setAttribute("id", "display_codigo");
            cardPedidos.setAttribute("id", "display_codigo");
            cardErro.removeAttribute("id");

            console.log(dados.erro);
            return;
        }

        // Pedido encontrado
        const pedido = dados.pedido;

        cardPedindoCodigo.setAttribute("id", "display_codigo");
        cardErro.setAttribute("id", "display_codigo");
        cardPedidos.removeAttribute("id");

        // Preencher os inputs
        document.getElementById("nome").value = pedido.Nome;
        document.getElementById("cpf").value = pedido.CPF;
        document.getElementById("pizza").value = pedido.Pizza;
        document.getElementById("total").value = pedido.Total;
        document.getElementById("endereco").value = pedido["Endereço"];

    } catch (erro) {
        console.error("Erro na consulta:", erro);
    }
}

formulario.addEventListener("submit", consultar_id);



function irPara_telaPizza(pizza){
    if (pizza == 'Calabresa'){
        window.location.href = "/pizzaCalabresa.html";
    }

    else if (pizza == 'Catupiry'){
        window.location.href = "/pizzaCatupiry.html";
    }

    else if (pizza == 'Margherita'){
        window.location.href = "/pizzaMargherita.html";
    }

    else if (pizza == 'Quatro Queijos'){
        window.location.href = "/pizzaQQ.html";
    }

    else if (pizza == 'Portuguesa'){
        window.location.href = "/pizzaPortuguesa.html";
    } 

    else { alert('nenhuma pagina encontrada') }
}


function selecionarPizza(pizza) {

    sessionStorage.setItem("pizzaEscolhida", pizza);
}


// Mandando e salvando os dados da PIZZA
async function enviarPizza(nome, preco) {

    const resposta = await fetch(`/pizza${nome}.html`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            pizza: nome,
            preco: preco
        })
    });

    const pizza = await resposta.json();

    console.log(pizza);

    window.location.href = "/dadosPedido.html";
}

// Mandandos os dados do CADASTRO
const cadastro = document.getElementById("formCadastro");

if (cadastro){

    cadastro.addEventListener("submit", async function(event) {

        // Impede a página de recarregar
        event.preventDefault();

        // Pegando os valores dos inputs
        const nome = document.getElementById("nome").value;
        const cpf = document.getElementById("cpf").value;
        const endereco = document.getElementById("endereco").value;

        // Enviando os dados para o Python
        const resposta = await fetch("/cadastro", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                nome: nome,
                cpf: cpf,
                endereco: endereco
            })
        });

        const dados = await resposta.json();

        console.log(dados);

        alert(dados.mensagem);

        // Recuperando a pizza escolhida
        const pizzaEscolhida = sessionStorage.getItem("pizzaEscolhida");

        // Redirecionando para a página correspondente
        irPara_telaPizza(pizzaEscolhida);
    });
}