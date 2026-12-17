import json
import unicodedata
from pathlib import Path
from difflib import SequenceMatcher

DATA_PATH = Path(__file__).resolve().parent.parent/ "data" / "products.json"

def load_products(path: Path = DATA_PATH) -> list[dict]:
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
    
def normalize_text(text:str) -> str:
    decomposed_text = unicodedata.normalize("NFD", text.lower().strip())
    without_accents = "".join(char for char in decomposed_text if unicodedata.category(char) != "Mn")
    return " ".join(without_accents.split())

def similarity_score(tokens: list[str], candidate_words: list[str]) -> int:
    if not tokens or not candidate_words:
        return 0 
    
    matched_tokens = 0 
    for token in tokens:
        if len(token) < 3:
            continue
        best_similarity = max((SequenceMatcher(None, token, word).ratio() for word in candidate_words))
        if best_similarity >= 0.75:
            matched_tokens += 1
            
    if matched_tokens == len(tokens):
        return 35
    if matched_tokens > 0:
        return 20
    return 0
    

def search_products(query: str, products: list[dict], limit: int = 5) -> list[dict]:
    cleaned_query = normalize_text(query)
    if not cleaned_query:
        return []
    
    tokens = cleaned_query.split()
    scored_matches: list[tuple[int, dict]] = []
    
    for product in products:
        norm_name = normalize_text(product["name"])
        norm_brand = normalize_text(product["brand"])
        norm_category = normalize_text(product["category"])
        norm_description = normalize_text(product["description"])
        
        score = 0
        
        if norm_name.startswith(cleaned_query):
            score += 100
        elif cleaned_query in norm_name:
            score += 60
            
        if norm_brand.startswith(cleaned_query) or cleaned_query in norm_brand:
            score += 40
        
        if cleaned_query in norm_category:
            score += 30
            
        searchable_text = f"{norm_name} {norm_brand} {norm_category} {norm_description}"
        if all (token in searchable_text for token in tokens):
            score += 25
        elif cleaned_query in norm_description:
            score += 15
            
        if score == 0:
            candidate_words = (norm_name + " " + norm_brand ).split()
            score += similarity_score(tokens, candidate_words)
            
        if score > 0:
            scored_matches.append((score, product))
        
    scored_matches.sort(key=lambda pair: (-pair[0], pair[1]["name"]))
    return [product for _, product in scored_matches[:limit]]