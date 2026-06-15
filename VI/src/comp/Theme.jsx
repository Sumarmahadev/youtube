import { Children, createContext,useContext,useState } from "react";


const ThemeContext=createContext();
export default function Theme(){
    const[Theme,setTheme]=useState("light")


return(
    <>


    <ThemeContext.Provider value={{Theme,setTheme}}>
    {Children}
    
    </ThemeContext.Provider>
</>
)
}

