import { useState } from 'react'

import './App.css'
import Api from './comp/Api.jsx'


import Search from './comp/Search.jsx'
function App() {
 {/*const [count, setCount] = useState(0)
function incren(){
   setCount(count+1)
}
function dec(){
  setCount(count-1)
}
function rest(){
  setCount(0)
}*/}
  return (
    <>{/*
      <h1>{count}</h1>
      <div>
        <button  onClick={incren} > increament</button>
      <button onClick={dec}>decrement</button>
      <button onClick={rest}>rest</button>
      </div>*/}

<Api/>
<Search/>
    </>

  )
}

export default App
