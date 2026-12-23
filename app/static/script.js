const API_BASE = "https://9a2e1162c9f3.ngrok-free.app/api/v1/task"; // Adjust if hosted elsewhere

async function fetchTasks() {
    try {
        const res = await fetch(`${API_BASE}/all`);
        if (!res.ok) throw new Error("No tasks found");
        const data = await res.json();
        renderTasks(data.tasks);
    } catch (err) {
        document.getElementById("task-list").innerHTML = "<p>No tasks found</p>";
    }
}

function renderTasks(tasks) {
    const list = document.getElementById("task-list");
    list.innerHTML = "";
    tasks.forEach(task => {
        const div = document.createElement("div");
        div.className = "task" + (task.completed ? " completed" : "");
        div.innerHTML = `
            <strong>${task.name}</strong><br>
            ${task.detail}<br>
            <small>Created: ${task.created || "N/A"} | Due: ${task.due || "N/A"}<br>
            ${task.completed ? `Completed: ${task.completed}` : ""}
            </small><br>
            ${!task.completed ? `<button onclick="completeTask(${task.id})">Mark Complete</button>` : ""}
        `;
        list.appendChild(div);
    });
}

async function addTask() {
    const name = document.getElementById("name").value;
    const detail = document.getElementById("detail").value;
    const due = document.getElementById("due").value;

    const payload = {
        name,
        detail,
        due: due ? new Date(due).toISOString() : null
    };

    const res = await fetch(`${API_BASE}/new`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
    });

    if (res.ok) {
        alert("Task added!");
        fetchTasks();
    } else {
        alert("Failed to add task.");
    }
}

async function completeTask(id) {
    const res = await fetch(`${API_BASE}/${id}/complete`, {
        method: "PATCH"
    });

    if (res.ok) {
        alert("Task marked as complete!");
        fetchTasks();
    } else {
        alert("Failed to complete task.");
    }
}

// Check if redirected from a push notification
window.addEventListener("load", () => {
    const urlParams = new URLSearchParams(window.location.search);
    const taskUrl = window.location.pathname;
    fetchTasks();

    if (taskUrl.includes("/all")) {
        // e.g., highlight all tasks
    } else if (/\/\d+$/.test(taskUrl)) {
        // you could implement a redirect to specific task if needed
    }
});
