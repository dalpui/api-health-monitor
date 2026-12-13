async function loadSummary() {
    try {
        const response = await fetch("/api/summary");

        if (!response.ok) {
            throw new Error("Failed to retrieve data");
        }

        const data = await response.json();

        document.getElementById("total-checks").textContent =
            data.total_checks;

        document.getElementById("average-response").textContent =
            data.average_response_time === null
                ? "--"
                : data.average_response_time.toFixed(1) + " ms";

        document.getElementById("healthy-count").textContent =
            data.healthy;

        document.getElementById("degraded-count").textContent =
            data.degraded;

        document.getElementById("unhealthy-count").textContent =
            data.unhealthy;

        const status = document.getElementById("connection-status");

        status.textContent = "● Online";
        status.style.color = "#3fb950";

        document.getElementById("last-updated").textContent =
            "Last updated: " + new Date().toLocaleTimeString();

    } catch (error) {
        console.error("Error:", error);

        const status = document.getElementById("connection-status");

        status.textContent = "● Disconnected";
        status.style.color = "#f85149";
    }
}

// Load data when the page opens
loadSummary();

// Refresh data every 30 seconds
setInterval(loadSummary, 30000);

async function loadApiCards() {
    try {
        const response = await fetch("/api/logs");

        if (!response.ok) {
            throw new Error("Failed to retrieve API logs");
        }

        const logs = await response.json();

        const latestApis = {};

        // Find the latest record for each API
        logs.forEach(log => {
            if (!latestApis[log.api_name]) {
                latestApis[log.api_name] = log;
            }
        });

        const container = document.getElementById("api-cards");

        container.replaceChildren();

        Object.values(latestApis).forEach(api => {

            const card = document.createElement("div");
            card.className = "api-card";

            const name = document.createElement("h3");
            name.textContent = api.api_name;
            card.appendChild(name);

            const status = document.createElement("span");
            status.className =
                "status-badge status-" + api.health.toLowerCase();

            status.textContent = api.health;
            card.appendChild(status);

            const details = [
                "HTTP Status: " + (api.status_code ?? "N/A"),
                "Response Time: " + api.response_time + " ms",
                "Threshold: " + api.threshold + " ms",
                "Last Checked: " +
                new Date(api.checked_at).toLocaleString()
            ];

            details.forEach(detail => {
                const paragraph = document.createElement("p");
                paragraph.textContent = detail;
                card.appendChild(paragraph);
            });

            container.appendChild(card);
        });

    } catch (error) {
        console.error("API cards error:", error);
    }
}

// Load API cards
loadApiCards();

// Refresh API cards every 30 seconds
setInterval(loadApiCards, 30000);

async function loadHistory() {
    try {
        const response = await fetch("/api/logs");

        if (!response.ok) {
            throw new Error("Failed to retrieve history");
        }

        const logs = await response.json();

        const table = document.getElementById("logs-table");

        table.replaceChildren();

        // Display the latest 50 records
        const selectedHealth =
            document.getElementById("health-filter").value;

        const filteredLogs = logs.filter(log =>
            selectedHealth === "All" ||
            log.health === selectedHealth
        );

        filteredLogs.slice(0, 50).forEach(log => {

            const row = document.createElement("tr");

            const values = [
                log.id,
                log.api_name,
                log.status_code ?? "N/A",
                log.response_time + " ms",
                log.health,
                new Date(log.checked_at).toLocaleString()
            ];

            values.forEach((value, index) => {
                const cell = document.createElement("td");

                if (index === 4) {
                    const badge = document.createElement("span");

                    badge.className =
                        "status-badge status-" +
                        log.health.toLowerCase();

                    badge.textContent = value;
                    cell.appendChild(badge);

                } else {
                    cell.textContent = value;
                }

                row.appendChild(cell);
            });

            table.appendChild(row);
        });

    } catch (error) {
        console.error("History error:", error);
    }
}

// Load monitoring history
loadHistory();

// Refresh history every 30 seconds
setInterval(loadHistory, 30000);

let responseChart = null;

async function loadChart() {
    try {
        const response = await fetch("/api/logs");

        if (!response.ok) {
            throw new Error("Failed to retrieve chart data");
        }

        const logs = await response.json();

        // Get the latest 60 records in chronological order
        const recentLogs = logs.slice(0, 60).reverse();

        const apiNames = [
            "JSONPlaceholder",
            "Open-Meteo",
            "GitHub"
        ];

        const colors = [
            "#58a6ff",
            "#3fb950",
            "#a371f7"
        ];

        const labels = recentLogs.map(log =>
            new Date(log.checked_at).toLocaleTimeString()
        );

        const datasets = apiNames.map((name, index) => ({
            label: name,

            data: recentLogs.map(log =>
                log.api_name === name
                    ? log.response_time
                    : null
            ),

            borderColor: colors[index],
            backgroundColor: colors[index],
            tension: 0.3,
            spanGaps: true,
            pointRadius: 3,
            borderWidth: 2
        }));

        // Performance threshold
        datasets.push({
            label: "Threshold (1000 ms)",
            data: recentLogs.map(() => 1000),
            borderColor: "#d29922",
            borderDash: [6, 6],
            pointRadius: 0,
            borderWidth: 2
        });

        const canvas = document.getElementById(
            "response-chart"
        );

        if (responseChart) {
            responseChart.data.labels = labels;
            responseChart.data.datasets = datasets;
            responseChart.update("none");

        } else {
            responseChart = new Chart(canvas, {
                type: "line",

                data: {
                    labels: labels,
                    datasets: datasets
                },

                options: {
                    responsive: true,

                    plugins: {
                        legend: {
                            labels: {
                                color: "#e6edf3"
                            }
                        }
                    },

                    scales: {
                        x: {
                            ticks: {
                                color: "#8b949e",
                                maxTicksLimit: 10
                            },
                            grid: {
                                color: "#30363d"
                            }
                        },

                        y: {
                            beginAtZero: true,

                            title: {
                                display: true,
                                text: "Response Time (ms)",
                                color: "#8b949e"
                            },

                            ticks: {
                                color: "#8b949e"
                            },

                            grid: {
                                color: "#30363d"
                            }
                        }
                    }
                }
            });
        }

    } catch (error) {
        console.error("Chart error:", error);
    }
}

// Load chart
loadChart();

// Refresh chart every 30 seconds
setInterval(loadChart, 30000);

document.getElementById("health-filter")
    .addEventListener("change", loadHistory);