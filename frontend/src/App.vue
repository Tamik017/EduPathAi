<template>
  <div class="min-h-screen bg-gray-50">
    <NavigationBar />
    <router-view />
  </div>
</template>

<script setup>
import NavigationBar from './components/NavigationBar.vue'
</script>