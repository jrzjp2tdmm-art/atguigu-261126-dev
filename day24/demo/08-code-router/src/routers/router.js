import {createRouter , createWebHashHistory} from 'vue-router'
import Home from '../components/Home.vue'
import List from '../components/List.vue'
import Add from '../components/Add.vue'
import Update from '../components/Update.vue'


let router = createRouter({
    history: createWebHashHistory(),
    routes:[
        {
            path : "/",
            components : {
                default : Home,
                homeView : Home
            }
        },
        {
            path : "/list",
            components : {
                default : List,
                listView : List
            }
        },
        {
            path : "/add",
            components : {
                default : Add,
                addView : Add
            }
        },
        {
            path : "/update",
            components : {
                default : Update,
                updateView : Update
            }
        },
        {
            path : "/showAll",
            redirect : "/list" // 重定向
        }
    ]
})

export default router