<script>
    export default{
        name: "Penza Home",

        mounted() {
            this.$emit('change-background', "black")
            this.$emit('change-nav', "lightgreen")
        },

        unmounted() {
            this.$emit('change-background', "setToDefault")
            this.$emit('change-nav', 'setToDefault')
        },
    }
</script>

<template>
    <div>
        <p>Hi, welcome to this page</p>


    </div>
</template>

<style scoped>
    *{
        color: green;
    }
</style>