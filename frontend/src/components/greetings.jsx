import React from 'react'

const Greetings = () => {
    const username = localStorage.getItem("username")
  return (
    <div className='flex flex-col items-center justify-center gap-7 m-10'>
      <h1 className='text-5xl'>Hey! {username} </h1>
      <h2 className='text-2xl'>This Is Your Personal Assistant!</h2>
    </div>
  )
}

export default Greetings
