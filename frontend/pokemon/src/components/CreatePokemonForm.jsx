import { useState } from 'react'

export default function CreatePokemonForm({ createPokemon }) {

  console.log(createPokemon)
  const [pokemonName, setPokemonName] = useState('')
  const [pokemonLevel, setPokemonLevel] = useState(1)

  const handleSubmit = async (e) => {
    e.preventDefault();

    const newPokemonData = {
        name: pokemonName,
        level: Number(pokemonLevel),
        captured: false 
    };
    await createPokemon(newPokemonData);
  }

return (
    <div className="add-pokemon-form" style={{ border: '1px solid black', padding: '10px', marginTop: '20px' }}>
      <h3>Create a Pokemon</h3>
      <form onSubmit={handleSubmit}>
        <div>
          <label>Name: </label>
          <input 
            type="text" 
            value={pokemonName} 
            onChange={(e) => setPokemonName(e.target.value)} 
            required 
          />
        </div>
        <div>
          <label>Level: </label>
          <input 
            type="number" 
            min="1"
            max="100"
            value={pokemonLevel} 
            onChange={(e) => setPokemonLevel(e.target.value)} 
            required 
          />
        </div>
        <button type="submit" style={{ marginTop: '10px', backgroundColor: 'green', color: 'white' }}>
          Add to Database
        </button>
      </form>
    </div>
  );
}