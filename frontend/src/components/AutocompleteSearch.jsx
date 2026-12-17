import { useEffect, useState } from "react";

const API_BASE_URL = "http://127.0.0.1:8000";

export default function AutocompleteSearch({ onSelectProduct }) {
  const [query, setQuery] = useState("");
  const [suggestions, setSuggestions] = useState([]);
  const [selectedProduct, setSelectedProduct] = useState(null);
  const [isOpen, setIsOpen] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    const trimmed = query.trim();

    if (!trimmed) {
      setSuggestions([]);
      setIsOpen(false);
      setError("");
      setIsLoading(false);
      return;
    }

    const controller = new AbortController();
    const timerId = setTimeout(async () => {
      setIsLoading(true);
      setError("");

      try {
        const params = new URLSearchParams({ query: trimmed, limit: "5" });
        const response = await fetch(
          `${API_BASE_URL}/api/autocomplete?${params.toString()}`,
          { signal: controller.signal }
        );

        if (!response.ok) {
          throw new Error(`Request failed (${response.status})`);
        }

        const data = await response.json();
        setSuggestions(data.results ?? []);
        setIsOpen(true);
      } catch (err) {
        if (err.name !== "AbortError") {
          setError("Could not load suggestions.");
          setSuggestions([]);
          setIsOpen(true);
        }
      } finally {
        setIsLoading(false);
      }
    }, 250);

    return () => {
      clearTimeout(timerId);
      controller.abort();
    };
  }, [query]);

  function handleSelect(product) {
    setSelectedProduct(product);
    setQuery(product.name);
    setIsOpen(false);
    if (onSelectProduct) {
      onSelectProduct(product);
    }
  }

return (
    <div className="search-wrapper">
      <label htmlFor="product-search" className="search-label">
        Pesquisar catálogo
      </label>
      <input
        id="product-search"
        type="text"
        className="search-input"
        value={query}
        placeholder="Ex.: MacBook, iPhone, Python..."
        autoComplete="off"
        onChange={(e) => {
          setQuery(e.target.value);
          setSelectedProduct(null);
        }}
        onFocus={() => {
          if (query.trim() && suggestions.length > 0) {
            setIsOpen(true);
          }
        }}
      />

      {isLoading && <p className="search-status">A pesquisar...</p>}

      {isOpen && !isLoading && (
        <ul role="listbox" className="suggestions-list">
          {error ? (
            <li className="suggestion-item suggestion-error">{error}</li>
          ) : suggestions.length === 0 ? (
            <li className="suggestion-item suggestion-empty">
              Nenhum produto encontrado para &ldquo;{query}&rdquo;.
            </li>
          ) : (
            suggestions.map((item) => (
              <li
                key={item.id}
                role="option"
                aria-selected={selectedProduct?.id === item.id}
                onClick={() => handleSelect(item)}
                className="suggestion-item"
              >
                <div className="suggestion-name">{item.name}</div>
                <div className="suggestion-meta">
                  {item.brand} · {item.category} · €{Number(item.price).toFixed(2)}
                </div>
              </li>
            ))
          )}
        </ul>
      )}

      {selectedProduct && (
        <div className="selected-card">
          <strong>Selecionado:</strong> {selectedProduct.name}
          <div className="selected-description">{selectedProduct.description}</div>
        </div>
      )}
    </div>
  );
}