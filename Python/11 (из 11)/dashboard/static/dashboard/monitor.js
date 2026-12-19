const url = document.querySelector("main").dataset.metricsUrl;
const history = {cpu: [], memory: [], time: []};
const maxPoints = 30;

function draw(id, values, color) {
    const canvas = document.getElementById(id);
    const ctx = canvas.getContext("2d");
    const width = canvas.width;
    const height = canvas.height;
    const left = 38, right = 10, top = 14, bottom = 25;
    const plotWidth = width - left - right;
    const plotHeight = height - top - bottom;

    ctx.clearRect(0, 0, width, height);
    ctx.font = "11px Arial";
    for (let mark = 0; mark <= 100; mark += 25) {
        const y = top + plotHeight * (1 - mark / 100);
        ctx.strokeStyle = "#dce4ea";
        ctx.beginPath();
        ctx.moveTo(left, y);
        ctx.lineTo(width - right, y);
        ctx.stroke();
        ctx.fillStyle = "#52677a";
        ctx.fillText(mark + "%", 0, y + 4);
    }

    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    ctx.lineWidth = 2;
    ctx.beginPath();
    values.forEach((value, i) => {
        const x = left + i * plotWidth / (maxPoints - 1);
        const y = top + plotHeight * (1 - value / 100);
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
    });
    ctx.stroke();
    if (values.length === 1) {
        ctx.beginPath();
        ctx.arc(left, top + plotHeight * (1 - values[0] / 100), 3, 0, 2 * Math.PI);
        ctx.fill();
    }
    if (history.time.length) {
        ctx.fillStyle = "#52677a";
        ctx.fillText(history.time[0], left, height - 5);
        ctx.textAlign = "right";
        ctx.fillText(history.time.at(-1), width - right, height - 5);
        ctx.textAlign = "left";
    }
}

async function update() {
    try {
        const response = await fetch(url, {cache: "no-store"});
        if (!response.ok) throw new Error("HTTP " + response.status);
        const data = await response.json();

        ["cpu", "memory", "time"].forEach(key => {
            history[key].push(data[key]);
            if (history[key].length > maxPoints) history[key].shift();
        });
        document.getElementById("cpu-value").textContent = data.cpu + "%";
        document.getElementById("memory-value").textContent = data.memory + "%";
        draw("cpu", history.cpu, "#1675b7");
        draw("memory", history.memory, "#22966f");
        document.getElementById("status").textContent = "Обновлено: " + data.time;
    } catch (error) {
        document.getElementById("status").textContent = "Нет связи. Повторяем…";
    } finally {
        setTimeout(update, 2000);
    }
}

update();
