document.addEventListener('DOMContentLoaded', function () {

    let todosEventos = [];

    const calendar = new FullCalendar.Calendar(
        document.getElementById('calendar'),
        {

            initialView: 'dayGridMonth',

            locale: 'pt-br',

            height: "auto",

            // Abre o novo modal ao clicar no evento
            eventClick: function (info) {

                document.getElementById("tituloModal").textContent =
                    info.event.title;

                document.getElementById("descricaoModal").textContent =
                    info.event.extendedProps.descricao;

                document.getElementById("statusModal").textContent =
                    info.event.extendedProps.status
                        ? "CONCLUÍDO"
                        : "EM ANDAMENTO";

                bootstrap.Modal.getOrCreateInstance(
                    document.getElementById("myModal")
                ).show();

            },

            // Efeito ao passar o mouse
            eventDidMount: function (info) {

                info.el.style.cursor = "pointer";
                info.el.title = info.event.title;

            }

        }
    );

    calendar.render();

    // Carrega os eventos
    fetch("/eventos/")
        .then(response => response.json())
        .then(eventos => {

            todosEventos = eventos;

            calendar.addEventSource(eventos);

            // Preenche automaticamente as categorias
            const categorias = new Set();

            eventos.forEach(evento => {

                categorias.add(evento.extendedProps.categoria);

            });

            const select = document.getElementById("categoriaFiltro");

            categorias.forEach(categoria => {

                select.innerHTML += `
                    <option value="${categoria}">
                        ${categoria}
                    </option>
                `;

            });

        });

    // Função de filtro
    function aplicarFiltro() {

        const categoria = document.getElementById("categoriaFiltro").value;
        const prioridade = document.getElementById("prioridadeFiltro").value;

        calendar.removeAllEvents();

        todosEventos.forEach(evento => {

            const categoriaOK =
                categoria === "" ||
                evento.extendedProps.categoria === categoria;

            const prioridadeOK =
                prioridade === "" ||
                evento.extendedProps.prioridade === prioridade;

            if (categoriaOK && prioridadeOK) {

                calendar.addEvent(evento);

            }

        });

    }

    document.getElementById("categoriaFiltro")
        .addEventListener("change", aplicarFiltro);

    document.getElementById("prioridadeFiltro")
        .addEventListener("change", aplicarFiltro);

});