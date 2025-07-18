import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import 'bootstrap/dist/css/bootstrap.min.css'
import 'bootstrap/dist/js/bootstrap.bundle.min.js' 
import './style.css'
import AdminNavbar from '@/components/admin-nav.vue'
import UserNavbar from '@/components/user-nav.vue'
import Response from '@/components/response.vue'

const app = createApp(App)

app.component("AdminNavbar", AdminNavbar)
app.component("UserNavbar",UserNavbar)
app.component("Response",Response)

app.use(router)
app.mount('#app')