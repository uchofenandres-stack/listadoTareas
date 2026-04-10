(() => {
    if (!window.dashboardData || typeof Chart === "undefined") {
        return;
    }

    const dailyCtx = document.getElementById("dailyChart");
    if (dailyCtx) {
        new Chart(dailyCtx, {
            type: "line",
            data: {
                labels: window.dashboardData.dailyLabels,
                datasets: [
                    {
                        label: "Tareas creadas",
                        data: window.dashboardData.dailyCounts,
                        fill: false,
                        borderColor: "#0d6efd",
                        tension: 0.3,
                    },
                ],
            },
            options: { responsive: true, maintainAspectRatio: false },
        });
    }

    const statusCtx = document.getElementById("statusChart");
    if (statusCtx) {
        new Chart(statusCtx, {
            type: "doughnut",
            data: {
                labels: ["Completadas", "Pendientes"],
                datasets: [
                    {
                        data: [window.dashboardData.done, window.dashboardData.pending],
                        backgroundColor: ["#198754", "#ffc107"],
                    },
                ],
            },
            options: { responsive: true, maintainAspectRatio: false },
        });
    }
})();
