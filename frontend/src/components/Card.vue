<template>
  <div class="card">
    <div class="card-inner">
      <div class="card-front">{{ term.keyword }}</div>
      <div class="card-back">{{ term.description }}</div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Card',
  props: {
    term: { type: Object, required: true }
  }
};
</script>

<style lang="scss" scoped>
@use '@/assets/styles/card.scss' as *;
</style>