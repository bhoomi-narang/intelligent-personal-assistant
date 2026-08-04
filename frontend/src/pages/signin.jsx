import React, { useEffect } from 'react'
import {useState} from 'react'
import axios from 'axios';

const SignIn = () => {

    const [username, setUsername] = useState('')
    const [email, setEmail] = useState('')
    const [password, setPassword] = useState('')
    const [message, setMessage] = useState('')

    const handleClick =() => {
        const newData = {username:username,
            email: email,
            password:password
        }
        axios.post('http://127.0.0.1:8000/auth/signup', newData)
        .then((response) => {
            setUsername('')
            setEmail('')
            setPassword('')
            setMessage('Account Created Successfully!')
          setTimeout(() => {
            setMessage('')
          },3000)})
        .catch((error) => {
          console.log(error.response?.data)
          setMessage(error.response?.data?.detail || 'An error occurred. Please try again.')
          setTimeout(() => {
            setMessage('')
          },3000)});
    };
    

  return (
    <div className='flex flex-col items-center justify-center h-screen'>

      <div>
        {message && <p className='bg-gray-400 mt-0.5 p-2 w-100 items-center justify-center rounded text-black fixed top-3 right-3'>{message}</p>}
      </div>

      <div className='flex flex-col items-center justify-center h-screen '>
        <input type="text" placeholder="Username" className='border border-gray-300 rounded p-2 m-2 w-100' value={username} 
        onChange={(e)=> setUsername(e.target.value)} />

        <input type="email" placeholder="Email" className='border border-gray-300 rounded p-2 m-2 w-100' value={email} onChange={(e)=> setEmail(e.target.value)} />

        <input type="password" placeholder="password" className='border border-gray-300 rounded p-2 m-2 w-100' value={password} onChange={(e)=>setPassword(e.target.value)} />

        <button onClick={(e) => {e.preventDefault(); handleClick();}} className='bg-yellow-400 text-black font-bold rounded m-10 h-10 w-40'>SIGN UP</button>
        
        <div>
          <h3>Already have an account? <a href="/login" className='text-blue-400 hover:underline'>Login</a></h3>
        </div>

      </div>

    </div>
  )
}

export default SignIn
