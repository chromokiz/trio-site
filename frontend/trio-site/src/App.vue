<script setup></script>

<template>
  <body>

    <nav>
      <div>
        <router-link to="/" class="list-item">Home Page</router-link>
      </div>
      <div>
        <router-link to="example" class="list-item">Example Page</router-link>
      </div>
    </nav>
    
    <div>
      <router-view/>
    </div>
  </body>
</template>

<style scoped>
  body{
    background-color: lightgrey;
    margin-left: 3rem;
    margin-right: 3rem;
    padding-left: 2rem;
    padding-right: 2rem;
  }

  nav{
    padding-top: 1rem;
    display: flex;
    justify-content: space-evenly;
  }
</style>
