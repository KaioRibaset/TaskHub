// Modal Visualizar
document.addEventListener("DOMContentLoaded", function () {

    document.querySelectorAll(".visualizar").forEach(botao => {

        botao.addEventListener("click", function () {

            const id = this.dataset.id;

            fetch(`/tarefa/${id}/`)
                .then(response => response.json())
                .then(data => {

                    document.getElementById("tituloModal").textContent = data.titulo;
                    document.getElementById("descricaoModal").textContent = data.descricao;
                    document.getElementById("statusModal").textContent = data.status;

                    bootstrap.Modal.getOrCreateInstance(
                        document.getElementById("myModal")
                    ).show();

                });

        });

    });

    // Modal Excluir

    document.querySelectorAll(".btn-excluir").forEach(botao => {

        botao.addEventListener("click", function () {

            console.log("Clique em excluir");

            document.getElementById("nomeTarefa").textContent =
                this.dataset.titulo;

            document.getElementById("btnConfirmarExcluir").href =
                `/delete_tarefa/${this.dataset.id}/`;

            bootstrap.Modal.getOrCreateInstance(
                document.getElementById("modalExcluir")
            ).show();

        });

    });

});