
document.addEventListener("DOMContentLoaded", () => {

    async function carregarClima() {

        const atualizacao = document.getElementById("ultima-atualizacao");

        try {

            const resposta = await fetch("/api/clima");

            if (!resposta.ok) {
                throw new Error("Não foi possível buscar os dados.");
            }

            const dados = await resposta.json();

            const clima = dados.clima;
            const estatisticas = dados.estatisticas;

            // DADOS DO CLIMA ATUAL
            document.getElementById("temperatura").textContent =
                clima.temperatura !== null ? `${clima.temperatura}°C` : "--°C";

            document.getElementById("sensacao").textContent =
                clima.sensacao_termica !== null ? `${clima.sensacao_termica}°C` : "--°C";

            document.getElementById("umidade").textContent =
                clima.umidade !== null ? `${clima.umidade}%` : "--%";

            document.getElementById("vento").textContent =
                clima.vento !== null ? `${clima.vento} km/h` : "-- km/h";

            const probabilidade = clima.probabilidade_chuva;

document.getElementById("chuva").textContent =
    probabilidade !== null && probabilidade !== undefined
        ? `${probabilidade}% — ${clima.classificacao_chuva}`
        : clima.classificacao_chuva ?? "Indisponível";

document.getElementById("condicao").textContent =
    probabilidade !== null && probabilidade !== undefined
        ? `Probabilidade de chuva: ${probabilidade}%`
        : "Probabilidade de chuva: Indisponível";

            // ESTATÍSTICAS
            document.getElementById("media-temperatura").textContent =
                estatisticas.media_temperatura !== null
                    ? `${estatisticas.media_temperatura}°C`
                    : "--°C";

            document.getElementById("max-temperatura").textContent =
                estatisticas.max_temperatura !== null
                    ? `${estatisticas.max_temperatura}°C`
                    : "--°C";

            document.getElementById("min-temperatura").textContent =
                estatisticas.min_temperatura !== null
                    ? `${estatisticas.min_temperatura}°C`
                    : "--°C";

            document.getElementById("total-registros").textContent =
                estatisticas.total_registros;

            // ÚLTIMA ATUALIZAÇÃO
            if (atualizacao) {
                atualizacao.textContent = `Última atualização: ${clima.horario ?? "Indisponível"}`;
            }

        } catch (erro) {

            console.error("Erro ao carregar o clima:", erro);

            if (atualizacao) {
                atualizacao.textContent = "Não foi possível carregar os dados.";
            }
        }
    }

    carregarClima();

});
