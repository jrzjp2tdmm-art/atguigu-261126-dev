import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './routers/router.js'

let myApp = createApp(App);
myApp.use(router);
myApp.mount('#app');
