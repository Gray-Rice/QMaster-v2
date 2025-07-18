<template>
  <div class="bg-layer"></div>
  <AdminNavbar />
    <div class="main_cont">
      <Response :messages="messages" />
      <!-- Subject display -->
      <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
            <h3 class="mt-4 text-center">Subjects</h3>
            <div class="p-3">
                <details v-for="subject in subjects" :key="subject.id" class="card mt-2 mb-2">
                <summary>{{ subject.code }} - {{ subject.name }}</summary>
                <div style="padding-left: 2%;">
                    <p><strong>ID:</strong> {{ subject.id }}</p>
                    <p><strong>Description:</strong> {{ subject.description }}</p>
                </div>
                </details>
            </div>
        </div>
      <!-- Add Subject -->
      <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
        <h3 class="mt-4 text-center">Add Subject</h3>
        <form @submit.prevent="add_sub">
          <input class="form-control mt-3" v-model="new_sub.code" placeholder="Course Code" required />
          <input class="form-control mt-3" v-model="new_sub.subject" placeholder="Subject Name" required />
          <input class="form-control mt-3" v-model="new_sub.description" placeholder="Description" required />
          <button class="btn btn-primary mt-3 mb-3" type="submit">Add</button>
        </form>
      </div>
  
      <!-- Edit Subject -->
      <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
        <h3 class="mt-4 text-center">Edit Subject</h3>
        <form @submit.prevent="edit_sub">
          <sub_list :subjects="subjects" v-model:sid="selectedSubjectId" />
          <input class="form-control mt-3" v-model="edit.name" placeholder="New Subject Name" required />
          <input class="form-control mt-3" v-model="edit.description" placeholder="New Description" required />
          <button class="btn btn-warning mt-3 mb-3" type="submit">Update</button>
        </form>
      </div>
  
      <!-- Delete Subject -->
      <div class="card mb-4 shadow-lg rounded-4 d-flex" style="margin:auto; max-width: 80vw;">
        <h3 class="mt-4 text-center">Delete Subject</h3>
        <form @submit.prevent="del_sub">
          <sub_list :subjects="subjects" v-model:sid="selectedSubjectId" />
          <button class="btn btn-danger mt-3 mb-3" type="submit">Delete</button>
        </form>
      </div>
    </div>
  </template>
  
  <script setup>
  import { ref, onMounted } from 'vue'
  import sub_list from '@/components/list/subject.vue'

  
  const subjects = ref([])
  const selectedSubjectId = ref('')
  const messages = ref([])
  
  const new_sub = ref({ code: '', subject: '', description: '' })
  const edit = ref({ name: '', description: '' })
  
  onMounted(fetchSubjects)
  
  async function fetchSubjects() {
    const res = await fetch('http://localhost:5000/api/subjects', {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${localStorage.getItem('token')}`
      },
    });
    const data = await res.json()
    subjects.value = data.subjects || []
  }
  
  async function add_sub() {
    try {
      const res = await fetch('http://localhost:5000/api/subjects', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify(new_sub.value)
      });

      const rawText = await res.clone().text();
      let data;

      try {
        data = rawText ? JSON.parse(rawText) : {};
      } catch (jsonErr) {
        console.error('Invalid JSON from server:', rawText);
        throw new Error('Invalid JSON response from server');
      }

      if (!res.ok) {
        messages.value = [{ type: 'error', text: data.error || 'Failed to add subject' }];
        return;
      }

      messages.value = [{ type: 'success', text: data.message || 'Subject added' }];
      fetchSubjects(); // refresh list
      new_sub.value = { code: '', subject: '', description: '' }; // reset form

    } catch (err) {
      console.error('add_sub() failed:', err);
      messages.value = [{ type: 'error', text: err.message || 'Unexpected error occurred while adding subject.' }];
    }
  }


  
  async function edit_sub() {
    const res = await fetch('/edit/subject', {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        id: selectedSubjectId.value,
        ...edit.value
      })
    })
    const data = await res.json()
    messages.value = [data.message || 'Subject updated']
    fetchSubjects()
  }
  
  async function del_sub() {
    if (!confirm('Are you sure you want to delete this subject?')) return
  
    const res = await fetch('/delete/subject', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ id: selectedSubjectId.value })
    })
    const data = await res.json()
    messages.value = [data.message || 'Subject deleted']
    fetchSubjects()
  }
  </script>
  