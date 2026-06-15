import React, { useState } from "react";


function Form(){
const [form ,setForm ]=useState({
    email:"",
    password:""
});

const handlechange=(e)=>{
    setForm({
        ...Form,[e.target.name]: e.target.value
    })
}

const handlesumbit=(e)=>{
    e.preventDefault();
    console.log(form)
}
return(
    <>
    
    <form  onSubmit={handlesumbit} >
<input type="email"  name ="email" value={Form.email}   onChange={handlechange} placeholder="enter your eamil" />
<input type="password" name="password" value={Form.password}  onChange={handlechange} placeholder="enter your password"/>


<button type="sumbit "  >Login</button>

    </form>
    
    </>
)

}

export default Form