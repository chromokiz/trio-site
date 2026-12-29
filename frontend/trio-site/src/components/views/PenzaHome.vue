<script>
    export default{
        name: "Penza Home",

        mounted() {
            this.$emit('change-background', "black")
            this.$emit('change-nav', "lightgreen")
            this.$emit('change-foot', "darkgreen")
        },

        unmounted() {
            this.$emit('change-background', "setToDefault")
            this.$emit('change-nav', 'setToDefault')
            this.$emit('change-foot', 'setToDefault')
        },
    }
</script>

<template>
    <div>
        <h1>Welcome to the Penza Sites</h1>

        <p>I will keep it 100 with you, this is a bunch of temp text. I just want to see what it looks like when a lot of text is here, and didnt want to use lorem ipsum.
            I am currently learning programming at WCTC, and in my free time I play league of legends and work on this site here. I am pretty close to 100% - ing both Fear and Hunger
            games, but I think that I may need a little more time to do so. I just need to complete one thing, its soooo close. My current project is creating a "library" for
            all the books from fear and hunger 1. I created a prototype one year ago, and it is time to recreate it now!
        </p>

        <hr>

        <h4>Active Project:</h4>
        <router-link to="penza/fhLibrary">Fear and Hunger 1 Library</router-link>
    </div>
</template>

<style scoped>
    *{
        color: green;
    }
</style>