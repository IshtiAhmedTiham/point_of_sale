export async function LoginPage() {
    const response = await fetch("pages/access_control/login.html")

    document.body.innerHTML = await response.text();

    const form = document.getElementById("login_form")

    form.addEventListener("submit", async (event) => {
        event.preventDefault()
        
        const data = {
            email: form.elements["email"].value,
            password: form.elements["password"].value
        }

        const response = await fetch("http://127.0.0.1:8000/api/v1/login/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (response.ok) {
            localStorage.setItem("token", result.token)
            window.location.hash = "#/dashboard"
            window.location.reload()
        } else {
            alert("Login failed");
        }

    })
}
