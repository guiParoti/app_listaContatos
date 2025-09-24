<script>
import Contact from './Contact.vue';
import axios from 'axios';
export default{
  name: 'App', 
  data(){
    return {
      contacts: []
    }
  },
  components: {
    Contact
  },

  mounted() {
    this.getContacts();
  },

  methods: {
    removeContact(contact){
      if (confirm('Você tem certeza que deseja remover este contato?'))
      this.contacts.splice(this.contacts.indexOf(contact),1)
    },

    
    async getContacts() {
      try {
        const response = await axios.get('http://127.0.0.1:5000/contacts');
        this.contacts = response.data.contacts; // Atualiza a lista de contatos
        console.log(this.contacts);
      } catch (error) {
        console.error('Failed to fetch contacts:', error);
      }
    },
      async createContact() {
        try {
          const response = await axios.post('http://127.0.0.1:5000/contacts', this.contact);
          this.contacts.push(response.data.contact); // Adiciona o novo contato à lista
          this.contact = { name: '', email: '', photo: '' }; // Limpa o formulário
        } catch (error) {
          console.error('Erro ao adicionar contato:', error);
        }
    },
    async updateContactName(contact, newName) {
      try {
        const response = await axios.patch(`http://127.0.0.1:5000/contacts/${contact.email}`, { name: newName });
        console.log(`Nome atualizado para: ${response.data.contact.name}`);
      } catch (error) {
        console.error('Erro ao atualizar o nome do contato:', error);
      }
    },
        async removeContact(contact) {
      if (confirm(`Apagar o contato: ${contact.email}?`)) {
        try {
          await axios.delete(`http://127.0.0.1:5000/contacts/${contact.email}`);
          this.contacts.splice(this.contacts.indexOf(contact), 1); // Remove o contato da lista local
        } catch (error) {
          console.error('Erro ao remover o contato:', error);
        }
      }
    }
  }
}
  
</script>

<template>
  <div id="app">
    <h1 style="font-weight: bold;">Sua Lista de Contatos:</h1>
      <ul>
        <li v-for="contact in contacts" :key="contact.email">
          <contact :contact="contact" />
          <button v-on:click="removeContact(contact)">Remove</button>
        </li>
      </ul>
  </div>
</template>

<style scoped>

#app {
font-family: Avenir, Helvetica, Arial, sans-serif;
-webkit-font-smoothing: antialiased;
-moz-osx-font-smoothing: grayscale;
text-align: center;
color: #ffffff;
margin-top: 60px;
}

ul {
list-style-type: none;
padding: 10px;
}

li {
display: flex;
align-items: center;
justify-content: space-between;
padding: 10px;
margin: 10px;
border: 1px solid #ffffff; /* Adiciona uma borda cinza */
border-radius: 5px; /* Adiciona cantos arredondados */
transition: all 0.3s ease; /* Adiciona uma transição suave */

}

li:hover {
background-color: #919191; /* Altere a cor de fundo ao passar o mouse */
transform: scale(1.02); /* Aumenta ligeiramente o tamanho */
box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1); /* Adiciona uma sombra suave */
cursor: pointer;/* Altera o cursor para uma mão ao passar o mouse */
}

button {
background-color: #8a0900;
color: white;
border: none;
padding: 5px 10px;
border-radius: 5px;
cursor: pointer;
margin-left: 14px;
}
button:hover {
background-color: #d32f2f;
}
button:active {
background-color: #f44336;
}
button:focus {
outline: none;
}

</style>