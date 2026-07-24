import React from 'react'
import { Routes, Route } from 'react-router-dom'
import Login from './pages/login'
import Home from './pages/home'
import {useEffect} from 'react'

const App = () => {

  useEffect(() => {
    fetch("http://localhost:8000/health")
      .then(response => response.json())
      .then(data => console.log(data))
      .catch(error => console.error(error));
  }, []);

  return <div>My App</div>;
}

export default App
