import { logout } from "../pages/access_control/logout.js"

export async function sidebar(){
    const container = document.getElementById("sidebar-container")
    const response = await fetch("./components/sidebar.html")

    container.innerHTML = await response.text()

    const paths = Array.from(container.querySelectorAll("[data-route]"))

    function setActive() {
        const currentHash = window.location.hash || "#/";

        paths.forEach((link) => {
            const item = link.closest(".nav-item");
            if (!item) return;

            const isActive = link.dataset.route === currentHash;
            item.classList.toggle("active", isActive);

            if (isActive) {
                link.setAttribute("aria-current", "page");
            } else {
                link.removeAttribute("aria-current");
            }
        })
    }

        
    const logoutBtn = document.getElementById("logout-btn")
    
    console.log(logoutBtn)
    logoutBtn.addEventListener("click", (event) => {
        event.preventDefault()
        logout()
    })
    
    window.addEventListener("hashchange", setActive)
    setActive()
}