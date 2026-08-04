import React from 'react'
import { Routes, Route } from 'react-router-dom'
import LogIn from './pages/login'
import SignIn from './pages/signin'
import Home from './pages/home'
import {useEffect} from 'react'
import ProtectedRoute from './routes/ProtectedRoutes'

const App = () => {

  // useEffect(() => {
  //   fetch("http://localhost:8000/health")
  //     .then(response => response.json())
  //     .then(data => console.log(data))
  //     .catch(error => console.error(error));
  // }, []);

  return <div>

  <Routes>
    <Route path="/" element={
      <Home />} />
    <Route path="/signin" element={
        <SignIn />} />
    <Route path="/login" element={
        <LogIn />} />
  </Routes>

  </div>;
}

export default App
