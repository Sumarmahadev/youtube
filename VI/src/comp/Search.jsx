import { useState } from "react";

const fruits = ["Apple", "Mango", "Banana", "Orange", "Grapes"];

export default function Search() {
  const [fr, setFr] = useState("");

  const filteredFruits = fruits.filter((fruit) =>
    fruit.toLowerCase().includes(fr.toLowerCase())
  );

  return (
    <>
      <h1>Search Fruits</h1>

      <input
        type="search"
        placeholder="Search values"
        value={fr}
        onChange={(e) => setFr(e.target.value)}
      />

      <ul>
        {filteredFruits.map((fruit) => (
          <li key={fruit}>{fruit}</li>
        ))}


        
      </ul>
    </>
  );
}