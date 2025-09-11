<template>
  <div>
    <input v-focus placeholder="This should be focused on load" type="text" />
    <input placeholder="This is a normal input" type="text" />
  </div>
</template>

<script>
import { defineComponent } from 'vue';
import focusDirective from './directives/focusDirective';

export default defineComponent({
  name: 'App',
  directives: {
    focus: focusDirective
  }
});
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
  margin-top: 60px;
}
</style>