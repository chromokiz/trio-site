import ExampleSecond from '@/components/views/ExampleSecond.vue'
import HomePage from '@/components/views/HomePage.vue'
import PenzaHome from '@/components/views/penzaHome.vue'
import FungerLibrary from '@/components/views/FungerLibrary.vue'
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {name:"Home Page", path:"/", component:HomePage},
    {name:"Example Second", path:"/example", component:ExampleSecond},
    {name:"Penza Home", path:"/penza", component:PenzaHome},
    {name:"F&H Libary", path:"/penza/fhLibrary", component:FungerLibrary}
  ],
})

export default router
