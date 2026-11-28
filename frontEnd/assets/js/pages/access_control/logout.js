export function logout() {
    localStorage.removeItem("token")
    window.location.hash = "#/login"
}