document.addEventListener("DOMContentLoaded", function () {

    const csrfToken = document.querySelector("[name=csrfmiddlewaretoken]").value;

    document.querySelectorAll(".status-select").forEach(select => {

        select.addEventListener("change", function () {

            fetch(`/tarefa/${this.dataset.id}/status/`, {
                method: "POST",
                headers: {
                    "X-CSRFToken": csrfToken,
                    "Content-Type": "application/x-www-form-urlencoded"
                },
                body: `status=${this.value}`
            })
            .then(response => response.json())
            .then(data => {
                if (!data.sucesso) {
                    alert("Erro ao atualizar o status.");
                }
            })
            .catch(error => {
                console.error(error);
            });

        });

    });

});