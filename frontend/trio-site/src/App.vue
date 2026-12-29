<script>
  export default{
    name:"App",

    data(){
      return{
        bgColor : "lightgrey",
        navColor : "lightblue",
        footColor : "darkgrey",
        storedDefaultBgColor : "lightgrey",
        storedDefaultNavColor : "lightblue",
        storedDefaultFootColor : "darkgrey",
      }
    },

    methods: {
      changeBg(color){
        if(color == "setToDefault"){
          this.bgColor = this.storedDefaultBgColor
        }else{
          this.bgColor = color
        }
      },

      changeNav(color){
        if(color == "setToDefault"){
          this.navColor = this.storedDefaultNavColor
        }else{
          this.navColor = color
        }
      },

      changeFoot(color){
        if(color == "setToDefault"){
          this.footColor = this.storedDefaultFootColor
        }else{
          this.footColor = color
        }
      }
    }
  }
</script>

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
    
    <div class="side-squish">
      <router-view @change-background="changeBg" @change-nav="changeNav" @change-foot="changeFoot"/>
    </div>

    <footer></footer>
  </body>
</template>

<style scoped>
  body{
    background-color: v-bind(bgColor);
  }

  .side-squish{
    margin-left: 3rem;
    margin-right: 3rem;
    padding-left: 2rem;
    padding-right: 2rem;
  }

  nav{
    background-color: v-bind(navColor);
    padding-top: 1rem;
    padding-bottom: 1rem;
    display: flex;
    justify-content: space-evenly;
  }

  footer{
    background-color: v-bind(footColor);
    margin-top: 2rem;
    padding-top: 3rem;
    padding-bottom: 1rem;
  }
</style>
