<template>
  <DefaultLayout>
    <div class="cards-container">
      <Card v-for="t in terms" :key="t.keyword" :term="t" />
    </div>
  </DefaultLayout>
</template>

<script>
import axios from 'axios';
import Card from '@/components/Card.vue';
import DefaultLayout from '@/layouts/DefaultLayout.vue';

export default {
  name: 'Glossary',
  components: { Card, DefaultLayout },
  data() {
    return {
      terms: []
    };
  },
  mounted() {
    axios.get('http://localhost:8000/terms/')
      .then(res => { this.terms = res.data; })
      .catch(err => console.error(err));
  }
};
</script>

<style lang="scss" scoped>
@use '@/assets/styles/glossary.scss' as *;
</style>