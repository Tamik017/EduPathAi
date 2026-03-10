<template>
  <div class="space-y-4">
    <div class="flex flex-wrap gap-2">
      <button v-for="category in Object.keys(groupedTags)" :key="category"
              @click="selectedCategory = category"
              :class="[
                'px-3 py-1 rounded-full text-sm font-medium transition-colors',
                selectedCategory === category 
                  ? 'bg-primary-600 text-white' 
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              ]">
        {{ categoryNames[category] || category }}
      </button>
    </div>

    <div class="grid grid-cols-2 md:grid-cols-3 gap-3 max-h-60 overflow-y-auto p-2">
      <label v-for="tag in currentTags" :key="tag.id" 
             class="flex items-center space-x-2 p-2 rounded-lg hover:bg-gray-50 cursor-pointer">
        <input type="checkbox" 
               :value="tag.id"
               v-model="selectedTags"
               @change="updateSelection"
               class="h-4 w-4 text-primary-600 rounded border-gray-300 focus:ring-primary-500">
        <span class="text-sm text-gray-700">{{ tag.name }}</span>
      </label>
    </div>

    <div v-if="selectedTags.length > 0" class="flex flex-wrap gap-2 p-3 bg-gray-50 rounded-lg">
      <span v-for="tag in selectedTagObjects" :key="tag.id"
            class="px-3 py-1 bg-primary-100 text-primary-800 text-sm rounded-full flex items-center">
        {{ tag.name }}
        <button @click="removeTag(tag.id)" class="ml-2 text-primary-600 hover:text-primary-800">
          <svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
          </svg>
        </button>
      </span>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'

const props = defineProps({
  tags: {
    type: Array,
    required: true
  },
  modelValue: {
    type: Array,
    default: () => []
  }
})

const emit = defineEmits(['update:modelValue'])

const selectedTags = ref([...props.modelValue])
const selectedCategory = ref('programming')

const categoryNames = {
  'programming': 'Программирование',
  'data_science': 'Data Science',
  'design': 'Дизайн',
  'business': 'Бизнес',
  'languages': 'Языки',
  'mathematics': 'Математика',
  'physics': 'Физика',
  'humanities': 'Гуманитарные науки'
}

const groupedTags = computed(() => {
  const groups = {}
  props.tags.forEach(tag => {
    const category = tag.category || 'other'
    if (!groups[category]) groups[category] = []
    groups[category].push(tag)
  })
  return groups
})

const currentTags = computed(() => {
  return groupedTags.value[selectedCategory.value] || []
})

const selectedTagObjects = computed(() => {
  return props.tags.filter(tag => selectedTags.value.includes(tag.id))
})

watch(() => props.modelValue, (newVal) => {
  selectedTags.value = [...newVal]
})

const updateSelection = () => {
  emit('update:modelValue', selectedTags.value)
}

const removeTag = (tagId) => {
  selectedTags.value = selectedTags.value.filter(id => id !== tagId)
  updateSelection()
}
</script>