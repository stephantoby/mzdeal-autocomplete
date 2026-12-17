# MzDeal Autocomplete

Sistema de preenchimento automático para pesquisa de produtos, feito com **FastAPI** no backend e **React (Vite)** no frontend.

## Estrutura do projeto

```text
MzDeal Autocomplete/
├── backend/
│   ├── main.py         # API FastAPI (/api/autocomplete)
│   └── search.py       # Pesquisa, normalização e correção ortográfica
├── data/
│   └── products.json   # Catálogo de produtos (200+)
├── docs/screenshots/   # Capturas de ecrã
└── frontend/
    └── src/
        ├── App.jsx
        ├── index.css
        └── components/AutocompleteSearch.jsx
```

## Como correr localmente

### Backend

Na raiz do projeto:

```bash
pip install fastapi uvicorn
uvicorn backend.main:app --reload
```

A API corre em `http://127.0.0.1:8000` (docs em `http://127.0.0.1:8000/docs`).

### Frontend

Noutro terminal:

```bash
cd frontend
npm install
npm run dev
```

A app abre em `http://localhost:5173`.

## Exemplos

### Pesquisa por prefixo (máx. 5 sugestões)
![Pesquisa por prefixo](docs/screenshots/prefix-search.png)

### Correção ortográfica
![Correção ortográfica](docs/screenshots/spell-correction.png)

### Sem acentos e maiúsculas/minúsculas
![Sem acentos e maiúsculas](docs/screenshots/accents-case.png)

### Produto selecionado
![Produto selecionado](docs/screenshots/selected-product.png)

### Sem resultados
![Sem resultados](docs/screenshots/no-result.png)

### Backend indisponível
![Backend indisponível](docs/screenshots/error-state.png)

### Mobile
![Mobile](docs/screenshots/mobile-view.png)