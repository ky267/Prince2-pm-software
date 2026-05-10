const API_BASE = "/api";

/* =========================
   PAGE LOAD
========================= */

document.addEventListener("DOMContentLoaded", () => {
    loadProjects();
    loadDashboardStats();
    loadActivityFeed();
});

/* =========================
   MODAL CONTROLS
========================= */

function openProjectModal() {
    document.getElementById("projectModal").style.display = "flex";
}

function closeProjectModal() {
    document.getElementById("projectModal").style.display = "none";
}

/* =========================
   LOAD PROJECTS
========================= */

async function loadProjects() {

    try {

        const response = await fetch(`${API_BASE}/projects`);

        if (!response.ok) {
            throw new Error("Failed to load projects");
        }

        const projects = await response.json();

        const tableBody = document.getElementById("projects-table-body");

        tableBody.innerHTML = "";

        if (!projects.length) {

            tableBody.innerHTML = `
                <tr>
                    <td colspan="4">No projects found</td>
                </tr>
            `;

            return;
        }

        projects.forEach(project => {

            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${project.project_name || "Unnamed Project"}</td>

                <td>
                    Enterprise Client
                </td>

                <td>
                    <span style="
                        background:#1f7a1f;
                        padding:6px 12px;
                        border-radius:20px;
                        font-size:12px;
                    ">
                        ${project.status || "Active"}
                    </span>
                </td>

                <td>
                    <button onclick="viewProject(${project.id})">
                        Open
                    </button>
                </td>
            `;

            tableBody.appendChild(row);

        });

    } catch (error) {

        console.error("Error loading projects:", error);

    }

}

/* =========================
   CREATE PROJECT
========================= */

async function createProject() {

    const name = document.getElementById("projectName").value.trim();

    const description =
        document.getElementById("projectDescription").value.trim();

    if (!name) {
        alert("Project name is required");
        return;
    }

    try {

        const payload = {

            project_name: name,

            description: description,

            start_date: new Date().toISOString(),

            planned_end_date: new Date(
                new Date().setMonth(new Date().getMonth() + 3)
            ).toISOString(),

            budget_allocated: 0

        };

        console.log("Creating project:", payload);

        const response = await fetch(`${API_BASE}/projects`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(payload)

        });

        const result = await response.json();

        if (!response.ok) {

            console.error(result);

            throw new Error(result.error || "Failed to create project");

        }

        console.log("Project created:", result);

        closeProjectModal();

        document.getElementById("projectName").value = "";
        document.getElementById("projectClient").value = "";
        document.getElementById("projectDescription").value = "";

        await loadProjects();
        await loadDashboardStats();

        addActivity(`Created project "${name}"`);

        alert("Project created successfully");

    } catch (error) {

        console.error("Create project error:", error);

        alert(error.message);

    }

}

/* =========================
   DASHBOARD STATS
========================= */

async function loadDashboardStats() {

    try {

        const response = await fetch(`${API_BASE}/projects`);

        const projects = await response.json();

        document.getElementById("project-count").innerText =
            projects.length;

        let totalBudget = 0;

        projects.forEach(project => {

            if (project.budget_allocated) {

                totalBudget += parseFloat(project.budget_allocated);

            }

        });

        document.getElementById("budget-total").innerText =
            `$${totalBudget.toLocaleString()}`;

        document.getElementById("meeting-count").innerText =
            Math.floor(Math.random() * 12);

        document.getElementById("boq-count").innerText =
            Math.floor(Math.random() * 50);

    } catch (error) {

        console.error("Stats error:", error);

    }

}

/* =========================
   ACTIVITY FEED
========================= */

function loadActivityFeed() {

    const feed = document.getElementById("activity-feed");

    feed.innerHTML = `
        <div class="activity-item">
            System initialized successfully
        </div>

        <div class="activity-item">
            WhatsApp integration online
        </div>

        <div class="activity-item">
            Database connected
        </div>
    `;

}

function addActivity(message) {

    const feed = document.getElementById("activity-feed");

    const item = document.createElement("div");

    item.className = "activity-item";

    item.innerText = message;

    feed.prepend(item);

}

/* =========================
   VIEW PROJECT
========================= */

function viewProject(projectId) {

    alert(`Open project ${projectId}`);

}