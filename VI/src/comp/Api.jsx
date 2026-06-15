import React, { useState }  from "react";
import { useEffect} from "react";


export default  function Api(){
const[users,setUser]=useState([]);

useEffect (    ()=>{
    const res= fetch("https://fakestoreapi.com/products")
    .then((res)=>res.json())
    .then((data)=>setUser(data))
    .catch((error)=>{

        console.log(error("error fetchinhg useer"))
})
    },[]);

return(

    <>
    <h1>call api</h1>

    <div>

        {users.map((user)=> (
            <ul>
             <li key={user}>
                {user.id}
             </li>
 <li >{user.title}</li>
<li >{user.price}</li>
<img src={user.image}/>

            </ul>
           
))}
    </div>
    
    </>
)






}



