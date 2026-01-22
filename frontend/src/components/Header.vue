<template>
  <header class="site-header">
    <button class="home-button" @click="goHome">
      <svg class="button-icon" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" 
          d="M3 12l2-2m0 0l7-7 7 7m-9 2v10m4-10l2 2m-2-2l-2 2m0 0L5 20h14L12 4z"/>
      </svg>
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