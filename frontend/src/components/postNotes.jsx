import React from 'react'
import { useState } from 'react'
import axios from 'axios'

const postNotes = () => {
    const token = localStorage.getItem('token')
    const [title, setTitle] = useState('')
    const [content, setContent] = useState('')
    const [message, setMessage] = useState('')

    const handleClick = ()=>{
        const newNote={
            "title": title,
            "content": content
        }
        axios.post('http://127.0.0.1:8000/notes/new-note', 
        newNote,
        {headers :{
            'Authorization': `Bearer ${token}`
        }})
        .then((response)=>{
            setTitle('')
            setContent('')
            setMessage('Note Created Successfully!')
            setTimeout(() => {
                setMessage('')
            },3000)
        })
        .catch((error)=>{
            console.log(error.response?.data)
            setMessage(error.response?.data?.detail || 'An error occurred. Please try again.')
            setTimeout(() => {
                setMessage('')
            },3000)
        })
    }

  return (
    <div>
        <div>
            {message && <p className='bg-gray-400 mt-0.5 p-2 w-100 items-center justify-center rounded text-black fixed top-3 right-3'>{message}</p>}
        </div>

        <div className='flex flex-col m-10'>

        <input type="text"
        placeholder='Title' 
        value={title} 
        onChange={(e)=>setTitle(e.target.value)}
        className='border border-gray-300 rounded p-2 m-2 w-50'>
        </input>

        <textarea type="text"
        placeholder='Content' 
        value={content} 
        onChange={(e)=>setContent(e.target.value)}
        className='border border-gray-300 rounded p-2 m-2 w-50 h-50 flex items-start'>
        </textarea>

        <button 
        onClick={handleClick}
        className='p-5 bg-gray-400 rounded w-50 m-2'>Submit</button>

        </div>
    </div>
  )
}

export default postNotes
