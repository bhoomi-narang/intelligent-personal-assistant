import React from 'react'
import {useState} from 'react'
import axios from 'axios'

const LogIn = () => {

  const [username, setUsername] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [message, setMessage] = useState('') 

  const handleClick =() => {
    const logInData = {
      username: username,
      email: email,
      password: password
    }
    axios.post('http://127.0.0.1:8000/auth/login', logInData)
    .then((response)=>{
      console.log(response.data)
      setMessage('Logged In Successfully!')
      setTimeout(() => {
        setMessage('')
      },3000)
      localStorage.setItem('token', response.data.access_token)
      localStorage.setItem('username', response.data.user.username)
    })
    .catch((err) => {
      console.log(err.response?.data)
      const detail = err.response?.data?.detail
      if(Array.isArray(detail)){
        setMessage('Invalid username or password. Please try again.')
      }else{
        setMessage(detail || 'An error occured. Please try again.')
      }
      setTimeout(() => {
        setMessage('')
      },3000)})
  }

  return (
    <div className='flex flex-col items-center justify-center h-screen'>

      <div>
        {message && <p className='bg-gray-400 mt-0.5 p-2 w-100 items-center justify-center rounded text-black fixed top-3 right-3'>{message}</p>}
      </div>

      <div className='flex flex-col items-center justify-center h-screen '>

        <input type="email" placeholder="Email" className='border border-gray-300 rounded p-2 m-2 w-100' value={email} onChange={(e)=> setEmail(e.target.value)} />

        <input type="password" placeholder="password" className='border border-gray-300 rounded p-2 m-2 w-100' value={password} onChange={(e)=> setPassword(e.target.value)}/>

        <button onClick={handleClick} className='bg-yellow-500 text-black font-bold rounded m-10 h-10 w-40'>Log In</button>
      </div>

    </div>
  )
}

export default LogIn
