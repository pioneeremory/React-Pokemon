import { useEffect, useState } from 'react'

export default function PokemonDetails({ pokemon, level, captured, setLevel, setCaptured, savePokemon, destroyPokemon, createPokemon }) {

  const [count, setCount] = useState(0)
  console.log(pokemon)

  return (
    <>
      <h2>Edit Pokemon</h2>

      <p>Name: {pokemon.fields.name}</p>

      <div>
        <label>Level: </label>
        <input type='number' value={level} 
        onChange={(event) => setLevel(event.target.value)}
        />
      </div>

      <div>
        <label>Captured: </label>
        <input type='checkbox' checked={captured} 
        onChange={(event) => setCaptured(event.target.checked)}
        />
      </div>

      <p>Date Encountered: {pokemon.fields.date_encountered}</p>
      <p>Description: {pokemon.fields.description}</p>

      <button onClick={createPokemon}>Create Pokemon</button>
      <br></br>

      <button onClick={savePokemon}>Save Pokemon</button>
      <br></br>
      <button onClick={destroyPokemon}>Delete Pokemon</button>

    </>
  )
}