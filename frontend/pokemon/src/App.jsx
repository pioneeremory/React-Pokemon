import { use, useEffect, useState } from 'react'
import './App.css'
import PokemonDetails from './components/PokemonDetails'
import CreatePokemonForm from './components/CreatePokemon'

function App() {

  const BASE_URL = 'http://localhost:8000/api/v1'

  const [count, setCount] = useState(0)
  const [pokemonList, setPokemonList] = useState([])
  const [selectedPokemon, setSelectedPokemon] = useState('')
  const [selectedPokemonObject, setSelectedPokemonObject] = useState('')
  const [level, setLevel] = useState(1)
  const [captured, setCaptured] = useState(false)

  useEffect(() => {
    getPokemon()
  }, [])

  async function getPokemon() {
    const response = await fetch(`${BASE_URL}/pokemon/`);
    const data = await response.json();
    console.log(data)
    setPokemonList(data);

    if (data.length > 0) {
      const firstPokemon = data[0];
      setSelectedPokemon(String(firstPokemon.pk));
    }
  }

  useEffect(() => {
    if (selectedPokemon) {
      getDetailPokemon()
    }
  }, [selectedPokemon])

  async function getDetailPokemon() {
    const response = await fetch(`${BASE_URL}/pokemon/${selectedPokemon}/`);
    const data = await response.json();

    setSelectedPokemonObject(data[0]);
    setLevel(data[0].fields.level)
    setCaptured(data[0].fields.captured)
  }

  function handlePokemonChange(event) {
    setSelectedPokemon(event.target.value)
  }
  console.log(selectedPokemon)

  async function savePokemon() {
    await fetch(`${BASE_URL}/pokemon/${selectedPokemon}/`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        level: Number(level),
        captured: captured,
      }),
    });

    await getPokemon();
  }

    async function destroyPokemon() {
    await fetch(`${BASE_URL}/pokemon/${selectedPokemon}/`, {
      method: "DELETE",

    });

    await getPokemon();
  }
  async function createPokemon(newPokemon) {
    await fetch(`${BASE_URL}/pokemon/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(newPokemon),
    });
  }

  return (
    <>
      <h1>Pokemon Demo</h1>
      <CreatePokemonForm createPokemon={createPokemon} />
      <select value={selectedPokemon} onChange={handlePokemonChange}>
        {pokemonList.map((pokemon) => {
          return (
            <option key={pokemon.pk} value={pokemon.pk}>{pokemon.fields.name}</option>
          )
        })}
      </select>
      {selectedPokemonObject && <PokemonDetails pokemon={selectedPokemonObject} level={level} captured={captured} setLevel={setLevel} setCaptured={setCaptured} savePokemon={savePokemon} destroyPokemon={destroyPokemon}/>}
    </>
  )
}

export default App
