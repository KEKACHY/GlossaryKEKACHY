<template>
  <DefaultLayout>
    <section class="glossary">
      <div class="cards-container">
        <Card
          v-for="card in cards"
          :key="card.id"
          :title="card.term"
          :description="card.description"
        />
      </div>
    </section>
  </DefaultLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import Card from './Card.vue';

const cards = ref([]);

onMounted(async () => {
  try {
    const res = await fetch('http://localhost:3000/glossaries');
    const data = await res.json();
    cards.value = data;
  } catch (err) {
    console.error('Ошибка при загрузке глоссариев:', err);
  }
});
</script>

<style lang="scss" scoped>
@use '@/assets/styles/glossary.scss' as *;
</style>