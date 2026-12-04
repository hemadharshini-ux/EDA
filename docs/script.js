
let data = [];
let headers = [];
let chart = null;

document.getElementById("csvFile").addEventListener("change", function(e) {
    const file = e.target.files[0];
    if (!file) return;

    Papa.parse(file, {
        header: true,
        skipEmptyLines: true,

        complete: function(result) {
            data = result.data;
            headers = result.meta.fields || [];

            if (!headers.length || !data.length) {
                document.getElementById("status").textContent =
                    "Invalid or empty CSV file.";
                return;
            }

            document.getElementById("status").textContent =
                "Successfully loaded: " + file.name;

            analyzeData();
        },

        error: function() {
            document.getElementById("status").textContent =
                "Unable to read CSV file.";
        }
    });
});

function analyzeData() {
    let missing = 0;
    let duplicates = 0;
    const seen = new Set();

    data.forEach(row => {
        headers.forEach(h => {
            if (String(row[h] ?? "").trim() === "") {
                missing++;
            }
        });

        const key = JSON.stringify(headers.map(h => row[h]));

        if (seen.has(key)) {
            duplicates++;
        } else {
            seen.add(key);
        }
    });

    document.getElementById("rows").textContent = data.length;
    document.getElementById("columns").textContent = headers.length;
    document.getElementById("missing").textContent = missing;
    document.getElementById("duplicates").textContent = duplicates;

    showPreview();
    showQuality();
    showSummary();
    loadColumns();
    drawChart();
}

function showPreview() {
    let html = "<tr>";

    headers.forEach(h => {
        html += `<th>${escapeHTML(h)}</th>`;
    });

    html += "</tr>";

    data.slice(0, 10).forEach(row => {
        html += "<tr>";

        headers.forEach(h => {
            html += `<td>${escapeHTML(row[h] ?? "")}</td>`;
        });

        html += "</tr>";
    });

    document.getElementById("dataTable").innerHTML = html;
}

function showQuality() {
    let html = "<table><tr><th>Column</th><th>Missing Values</th></tr>";

    headers.forEach(h => {
        const count = data.filter(row =>
            String(row[h] ?? "").trim() === ""
        ).length;

        html += `<tr>
            <td>${escapeHTML(h)}</td>
            <td>${count}</td>
        </tr>`;
    });

    document.getElementById("quality").innerHTML =
        html + "</table>";
}

function showSummary() {
    let html = `
        <tr>
            <th>Column</th>
            <th>Count</th>
            <th>Mean</th>
            <th>Minimum</th>
            <th>Maximum</th>
        </tr>`;

    headers.forEach(h => {
        const values = data
            .map(row => String(row[h] ?? "").trim())
            .filter(v => v !== "" && Number.isFinite(Number(v)))
            .map(Number);

        if (values.length === 0) {
            html += `<tr>
                <td>${escapeHTML(h)}</td>
                <td>0</td>
                <td>—</td>
                <td>—</td>
                <td>—</td>
            </tr>`;
            return;
        }

        const mean = values.reduce((a, b) => a + b, 0) / values.length;

        html += `<tr>
            <td>${escapeHTML(h)}</td>
            <td>${values.length}</td>
            <td>${mean.toFixed(2)}</td>
            <td>${Math.min(...values)}</td>
            <td>${Math.max(...values)}</td>
        </tr>`;
    });

    document.getElementById("summaryTable").innerHTML = html;
}

function loadColumns() {
    const select = document.getElementById("columnSelect");
    select.innerHTML = "";

    headers.forEach(h => {
        const option = document.createElement("option");
        option.value = h;
        option.textContent = h;
        select.appendChild(option);
    });
}

function drawChart() {
    if (!data.length || !headers.length) return;

    const column = document.getElementById("columnSelect").value;
    const type = document.getElementById("chartType").value;

    const counts = {};

    data.forEach(row => {
        const value = String(row[column] ?? "").trim() || "Missing";
        counts[value] = (counts[value] || 0) + 1;
    });

    const labels = Object.keys(counts).slice(0, 20);

    if (chart) chart.destroy();

    chart = new Chart(document.getElementById("myChart"), {
        type: type,
        data: {
            labels: labels,
            datasets: [{
                label: "Number of Records",
                data: labels.map(x => counts[x]),
                backgroundColor: [
                    "#6c63ff", "#a78bfa", "#22c55e",
                    "#f59e0b", "#06b6d4", "#f472b6"
                ]
            }]
        },
        options: {
            responsive: true,
            scales: type === "pie" ? {} : {
                y: { beginAtZero: true }
            }
        }
    });
}

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, c => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[c]);
}

document.getElementById("chartType").addEventListener("change", drawChart);
document.getElementById("columnSelect").addEventListener("change", drawChart);
