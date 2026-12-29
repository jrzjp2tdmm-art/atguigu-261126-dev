import { createRouter , createWebHashHistory } from "vue-router";
import Home from '../components/Home.vue'
import Login from '../components/Login.vue'
let router = createRouter(
    {
        history : createWebHashHistory(),
        routes:[
            {
                path : "/login",
                component : Login
            },
            {
                path : "/home",
                component : Home
            },
            {
                path : "/",
                component : Login
            }
        ]
    }
);


router.beforeEach((to,from,next)=>{
    // 表示要请求路径为/home 表示去访问主页
    if(to.path == "/home"){ 
        // 先从session中获取用户名
        let userName = sessionStorage.getItem("userName");
        // 如果获取到 说明之前登录过了 
        if (userName != null){
            next(); // 放行
        }else{
            // 否则 表示未登录 跳转到登录界面
            next("/login");
        }
    }else{
        next();
    }   
});

router.afterEach((to,from)=>{
    console.log(`来自哪里${from.path} ，要去哪里${to.path}`)
})


export default router;


