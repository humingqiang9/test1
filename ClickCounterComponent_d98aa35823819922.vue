<template>
  <div class="click-counter">
    <button @click="incrementCounter" class="counter-button">
      Click me!
    </button>
    <p class="counter-display">You clicked the button {{ count }} times.</p>
  </div>
</template>

<script>
export default {
  name: 'ClickCounter',
  data() {
    return {
      count: 0
    }
  },
  methods: {
    incrementCounter() {
      this.count++;
    }
  }
}
</script>

<style scoped>
.click-counter {
  text-align: center;
  padding: 20px;
  font-family: Arial, sans-serif;
}

.counter-button {
  background-color: #4CAF50;
  border: none;
  color: white;
  padding: 15px 32px;
  text-align: center;
  text-decoration: none;
  display: inline-block;
  font-size: 16px;
  margin: 4px 2px;
  cursor: pointer;
  border-radius: 4px;
}

.counter-button:hover {
  background-color: #45a049;
}

.counter-display {
  margin-top: 20px;
  font-size: 18px;
  color: #333;
}
</style>