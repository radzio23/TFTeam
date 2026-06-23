# Interaktywny Dashboard TFT - System oparty na Grafowej Bazie Danych

## 📖 Opis projektu
Niniejszy projekt prezentuje praktyczne wykorzystanie natywnej grafowej bazy danych **Neo4j** do budowy interaktywnej aplikacji typu Single Page Application (SPA). Aplikacja służy jako inteligentny asystent do gry *Teamfight Tactics*.

Wykracza ona poza proste wyświetlanie danych. Dzięki modelowaniu złożonych powiązań w postaci grafu (bohaterowie, cechy, przedmioty, składniki), aplikacja w ułamku sekundy doradza graczowi najlepsze posunięcia – jak zmaksymalizować synergię drużyny oraz optymalnie wykorzystać dostępny ekwipunek bez obciążających złączeń (JOIN), charakterystycznych dla relacyjnych baz danych.

## Główne funkcjonalności
* **Dynamiczna analiza synergii:** Zarządzanie aktywnym składem postaci. Aplikacja w czasie rzeczywistym oblicza i wizualizuje aktywne oraz brakujące progi cech (np. `2 > 4 > 6`), umieszczając najważniejsze synergie na szczycie listy.
* **Multi-slot Optimizer (Podejście hybrydowe):** Algorytm rekomendujący 1, 2 lub 3 bohaterów, których warto dodać do drużyny. Optymalizacja działa w modelu hybrydowym: błyskawiczne odpytywanie grafu w **Cypher** połączone z wyliczaniem kombinacji za pomocą języka Python (`itertools`).
* **Inteligentny warsztat przedmiotów:** Zarządzanie ekwipunkiem i składnikami bazowymi. Zaimplementowana logika gracza przydziela zbudowane przedmioty najsilniejszym jednostkom na planszy, zachowując limit 3 slotów na postać.

## 🛠️ Stos technologiczny (Architektura trójwarstwowa)
* **Baza danych:** Neo4j (Natywna Grafowa Baza Danych)
* **Backend:** FastAPI (Python) - interfejs REST API
* **Frontend:** Vue.js (wykorzystany z Vanilla JS/HTML/CSS dla zachowania lekkości środowiska)
* **Infrastruktura:** Docker & Docker Compose

## 🚀 Jak uruchomić aplikację?

### Wymagania wstępne
Aby uruchomić aplikację, upewnij się, że masz zainstalowane na swoim komputerze środowisko **Docker** oraz **Docker Compose**.

### Instrukcja krok po kroku

1. **Sklonuj repozytorium**:
   ```bash
   git clone https://github.com/radzio23/TFTeam
   cd TFTeam
   ```

2. **Uruchomienie kontenerów:**
Wpisz w terminalu poniższą komendę, aby zbudować i podnieść wszystkie serwisy (Baza Neo4j, Backend FastAPI):

   ```bash
   docker-compose up -d --build
   ```

3. **Dostęp do aplikacji:**
Po poprawnym uruchomieniu, usługi będą dostępne pod następującymi adresami:
   Frontend: http://localhost
   Backend API (FastAPI Swagger UI): http://localhost:8000/docs
   Panel przeglądarki Neo4j: http://localhost:7474