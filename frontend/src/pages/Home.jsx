import React from 'react'
import Navbar from '../components/navbar'
import Greetings from '../components/greetings'
import GetNotes from '../components/getNotes'
import PostNotes from '../components/postNotes'

const Home = () => {
  return (
    <div>
      <Navbar/>
      <Greetings/>
      <GetNotes/>
      <PostNotes/>
    </div>
  )
}

export default Home
