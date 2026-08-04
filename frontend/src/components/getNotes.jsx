import axios from 'axios'
import React from 'react'
import { useState } from 'react'

const getNotes = () => {
    const token = localStorage.getItem("token")
    const [data, setData] = useState('')
    const handleClick=()=>{
        axios.get('http://127.0.0.1:8000/notes', {
            headers: {
                'Authorization ': `Bearer ${token}`
            }
        })
        .then((response)=>{
           
            console.log(response)
        })
        .catch((error)=>{
            console.log(error)
        })
    }
  return (
    <div className='m-10'>
      <button 
      onClick={handleClick}
      className='p-5 bg-gray-400 rounded w-50 m-2'>
        Get Notes
      </button>
      
    </div>
  )
}

export default getNotes
