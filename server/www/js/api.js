const API_BASE = "http://localhost:9092";

async function request(path, method = "GET", body = null) {
  const options = {
    method,
    headers: {
      "Accept": "application/json",
    },
  };

  if (body !== null) {
    options.headers["Content-Type"] = "application/json";
    options.body = JSON.stringify(body);
  }

  const res = await fetch(API_BASE + path, options);

  const text = await res.text();
  let data = null;

  if (text) {
    try {
      data = JSON.parse(text);
    } catch {
      data = text;
    }
  }

  if (!res.ok) {
    throw new Error(
      (data && (data.detail || data.message)) || `HTTP ${res.status}`
    );
  }

  return data;
}

function showOutput(data) {
  const el = document.getElementById("output");
  el.textContent = typeof data === "string" ? data : JSON.stringify(data, null, 2);
}

function renderUsers(containerId, users) {
  const container = document.getElementById(containerId);
  container.innerHTML = "";

  if (!users || users.length === 0) {
    container.innerHTML = "<div class='user'>No users found.</div>";
    return;
  }

  users.forEach((user) => {
    const div = document.createElement("div");
    div.className = "user";
    div.innerHTML = `
      <strong>${user.name ?? "(no name)"}</strong>
      <div><b>ID:</b> ${user.id ?? "-"}</div>
      <div><b>Email:</b> ${user.email ?? "-"}</div>
      ${user.password !== undefined ? `<div><b>Password:</b> ${user.password}</div>` : ""}
    `;
    container.appendChild(div);
  });
}

async function loadPublicUsers() {
  try {
    const users = await request("/api/get_users");
    renderUsers("publicUsers", users);
    showOutput(users);
  } catch (err) {
    showOutput(err.message);
  }
}

async function loadAdminUsers() {
  try {
    const users = await request("/api/admin/users");
    renderUsers("Users", users);
    showOutput(users);
  } catch (err) {
    showOutput(err.message);
  }
}

async function handleCreateUser() {
  try {
    const name = document.getElementById("createName").value.trim();
    const email = document.getElementById("createEmail").value.trim();
    const password = document.getElementById("createPassword").value;

    const result = await request("/api/create_user", "POST", {
      name,
      email,
      password,
    });

    showOutput(result);
    await loadPublicUsers();
  } catch (err) {
    showOutput(err.message);
  }
}

async function handleLogin() {
  try {
    const email = document.getElementById("loginEmail").value.trim();
    const password = document.getElementById("loginPassword").value;

    const result = await request("/api/login", "POST", {
      email,
      password,
    });

    showOutput(result);
  } catch (err) {
    showOutput(err.message);
  }
}

async function handleChangeUsername() {
  try {
    const id = document.getElementById("changeUserId").value.trim();
    const email = document.getElementById("changeUserEmail").value.trim();
    const username = document.getElementById("changeUsername").value.trim();

    const result = await request(
      `/api/change_username/${encodeURIComponent(username)}`,
      "PATCH",
      { id, email }
    );

    showOutput(result);
    await loadPublicUsers();
  } catch (err) {
    showOutput(err.message);
  }
}

async function handleDeleteUser() {
  try {
    const userId = document.getElementById("deleteUserId").value.trim();

    const result = await request(
      `/api/delete_user/${encodeURIComponent(userId)}`,
      "DELETE"
    );

    showOutput(result);
    await loadPublicUsers();
  } catch (err) {
    showOutput(err.message);
  }
}

loadPublicUsers();
