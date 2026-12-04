const formEmprestimo = document.getElementById("form-emprestimo");
const resultadoEmprestimo = document.getElementById("resultado-emprestimo");
const formMulta = document.getElementById("form-multa");
const resultadoMulta = document.getElementById("resultado-multa");

function formatarMoedaBRL(valor) {
  return Number(valor).toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL",
  });
}

function exibirResultado(elemento, tipo, titulo, detalhes) {
  elemento.className = `result ${tipo}`;
  elemento.innerHTML = `<strong>${titulo}</strong><div>${detalhes}</div>`;
}

function extrairMensagemErro(payload, fallback) {
  if (!payload) return fallback;
  if (typeof payload.detail === "string") return payload.detail;
  if (Array.isArray(payload.detail) && payload.detail.length > 0) {
    return payload.detail.map((item) => item.msg).join("; ");
  }
  return fallback;
}

formEmprestimo.addEventListener("submit", async (event) => {
  event.preventDefault();

  const body = {
    perfil: document.getElementById("emp-perfil").value,
    livros_atuais: Number(document.getElementById("emp-atuais").value),
    livros_solicitados: Number(document.getElementById("emp-solicitados").value),
    possui_pendencia: document.getElementById("emp-pendencia").checked,
  };

  try {
    const response = await fetch("/api/emprestimos/validar", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });

    const data = await response.json();

    if (!response.ok) {
      exibirResultado(
        resultadoEmprestimo,
        "error",
        "Empréstimo Recusado",
        extrairMensagemErro(data, "Não foi possível validar o empréstimo.")
      );
      return;
    }

    exibirResultado(
      resultadoEmprestimo,
      "success",
      "Empréstimo Aprovado",
      `Prazo de devolução: <b>${data.prazo_devolucao_dias} dias</b> · Total de livros após empréstimo: <b>${data.total_livros_apos_emprestimo}/${data.limite_perfil}</b>.`
    );
  } catch (err) {
    exibirResultado(
      resultadoEmprestimo,
      "error",
      "Erro de Comunicação",
      `Não foi possível conectar à API FastAPI (${err.message}).`
    );
  }
});

formMulta.addEventListener("submit", async (event) => {
  event.preventDefault();

  const body = {
    perfil: document.getElementById("multa-perfil").value,
    dias_atraso: Number(document.getElementById("multa-dias").value),
  };

  try {
    const response = await fetch("/api/multas/calcular", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });

    const data = await response.json();

    if (!response.ok) {
      exibirResultado(
        resultadoMulta,
        "error",
        "Entrada Inválida",
        extrairMensagemErro(data, "Não foi possível calcular a multa.")
      );
      return;
    }

    const avisoTeto = data.teto_atingido ? " · <b>Teto máximo de R$ 150,00 aplicado</b>" : "";
    exibirResultado(
      resultadoMulta,
      "success",
      `Multa calculada: ${formatarMoedaBRL(data.valor_multa)}`,
      `Faixa aplicada: ${data.faixa_aplicada}${avisoTeto}.`
    );
  } catch (err) {
    exibirResultado(
      resultadoMulta,
      "error",
      "Erro de Comunicação",
      `Não foi possível conectar à API FastAPI (${err.message}).`
    );
  }
});
