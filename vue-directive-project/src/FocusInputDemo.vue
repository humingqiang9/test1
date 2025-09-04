<template>
  <div>
    <p>这是一个自定义指令聚焦输入框的示例：</p>
    <input v-focus class="input-box" type="text" placeholder="这个输入框会自动聚焦" />
  </div>
</template>

<script>
export default {
  name: 'FocusInputDemo',
  directives: {
    focus: {
      // 当被绑定的元素插入到 DOM 中时……
      mounted(el) {
        // 聚焦元素
        el.focus()
      }
    }
  }
}
</script>

<style scoped>
.input-box {
  padding: 8px;
  font-size: 16px;
  border: 1px solid #ccc;
  border-radius: 4px;
}
</style>