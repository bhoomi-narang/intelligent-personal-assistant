import React from 'react'

const Navbar = () => {
  return (
    <div className='flex items-center justify-around h-20 bg-gray-800 text-white p-4'>
        <div>
            <h1>Intelligent Personal Assistant</h1>
        </div>
        <div className='flex item-center gap-10'>
            <a className='text-blue-400 hover:underline' href="/signin">SignIn</a>
            <a className='text-blue-400 hover:underline' href="/login">LogIn</a>
        </div>
    </div>
  )
}

export default Navbar
