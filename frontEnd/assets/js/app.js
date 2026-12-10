import { sidebar } from "./components/sidebar.js"
import { topbar } from "./components/topbar.js"
import { initRouter } from "./router.js"

const token = localStorage.getItem("token")

if (token) {
    await sidebar()
    await topbar()
}

initRouter()