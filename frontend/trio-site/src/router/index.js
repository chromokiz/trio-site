import ExampleSecond from '@/components/views/ExampleSecond.vue'
import HomePage from '@/components/views/HomePage.vue'
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {name:"Home Page", path:"/", component:HomePage},
    {name:"Example Second", path:"/example", component:ExampleSecond}
  ],
})

export default router
