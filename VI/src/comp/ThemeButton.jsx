import React, { useContext, useState } from "react";
import{ThemeContext} from 'react'
import Theme from "./Theme";
function ThemeButton(){
const{Theme,setTheme}=useContext(ThemeContext)

    return(
        

<>

<button style={{background:Theme==="light" ? "#fff": "#333" ,color:Theme==="light" ? "#000" 
    : "#fff"}} onClick={()=>setTheme(Theme==="light" ? "dark":"light")}> TogleTheme

</button>
</>

    )
}

export default ThemeButton