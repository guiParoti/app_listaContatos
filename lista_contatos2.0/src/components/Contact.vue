<script>
export default {
    name: 'Contact',
    props: {
        contact: {
            type: Object,
            required: true
        }
    }
}
</script>

<template>
    <div>
        <img :src="contact.photo" alt="contact.photo">
        <p>{{contact.name}}</p>
        <p>{{contact.email}}</p>
    </div>
</template>

<style scoped>

img {
    width: 50px;
    height: 50px;
    border-radius: 50%;
    margin-right: 10px;
}

.contact-info p{
    margin: 0;
    padding: 0;
}

p{
display: inline-block;
margin:0;
padding-left: 10px;
flex-wrap: w;
}

div
{
display: flex;
align-items: center;
margin-bottom: 10px;
}
</style>