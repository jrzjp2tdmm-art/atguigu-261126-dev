import {createRouter , createWebHashHistory} from 'vue-router'
import List from '../components/List.vue'
import Show from '../components/Show.vue'

let router = createRouter({
    history: createWebHashHistory(),
    routes:[
        {
            path : "/list/:name",
            name : "list",
            components:{
                list : List

            }
        },
        {
            path : "/show",
            components:{
                show : Show
            }
        }
       
    ]
})

export default router