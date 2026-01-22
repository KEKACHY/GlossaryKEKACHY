<template>
  <header class="site-header">
    <button class="home-button" @click="goHome">
      <img class="button-icon" src="@/assets/img/book.svg" alt="book icon">
      <span>Глоссарий</span>
    </button>
  </header>
</template>

<script>
export default {
  name: 'Header',
  methods: {
    goHome() {
      window.location.href = '/';
    }
  }
};
</script>

<style lang="scss" scoped>
@use '@/assets/styles/header.scss' as *;
</style>