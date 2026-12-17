import { useState } from "react";
import AutocompleteSearch from "./components/AutocompleteSearch";

export default function App() {
  const [activeProduct, setActiveProduct] = useState(null);

  return (
    <main className="page-container">
      <h1 className="page-title">Catálogo Autocomplete</h1>
      <AutocompleteSearch onSelectProduct={setActiveProduct} />
    </main>
  );
}